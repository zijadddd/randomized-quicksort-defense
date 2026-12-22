from __future__ import annotations

import asyncio
import json
import multiprocessing as mp
import time
import tracemalloc
from contextlib import suppress
from multiprocessing.connection import Connection

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from algorithms import (
  SortMetrics,
  randomized_quick_sort,
  quick_sort_random_lomuto,
  quick_sort_random_hoare,
  quick_sort_last_pivot,
  quick_sort_median_of_three,
  quick_sort_fixed_seed,
  quick_sort_three_way,
  introsort,
  timsort_builtin,
  merge_sort,
  heap_sort,
)
from records import COLLATIONS, KLJUC, unwrap, wrap

app = FastAPI()

# Ogranicenja servera. MAX_BODY_BYTES je bitan i za chunked zahtjeve.
MAX_BODY_BYTES = 64 * 1024
MAX_ITEMS = 3000
MAX_CONCURRENT_SORTS = 2
SORT_TIMEOUT_SECONDS = 3.0
MAX_WORKER_MEMORY_BYTES = 512 * 1024 * 1024 
# Objekti su veci od brojeva (3000 objekata ~ 150–250 KB), pa imaju vlastiti limit.
MAX_OBJECT_BODY_BYTES = 1024 * 1024
MAX_KEY_LENGTH = 100

# Limit je po jednom Uvicorn worker procesu.
_slots = asyncio.Semaphore(MAX_CONCURRENT_SORTS)
_ctx = mp.get_context("spawn")

ALGORITHMS = {
  "randomized": ("Randomized Quick Sort (Simple)", randomized_quick_sort),
  "lomuto": ("Randomized Quick Sort (Lomuto)", quick_sort_random_lomuto),
  "hoare": ("Randomized Quick Sort (Hoare)", quick_sort_random_hoare),
  "last": ("Quick Sort (Last Pivot)", quick_sort_last_pivot),
  "median": ("Quick Sort (Median of Three)", quick_sort_median_of_three),
  "fixed-seed": ("Randomized Quick Sort (Fixed Seed)", quick_sort_fixed_seed),
  "three-way": ("Randomized Quick Sort (3-Way Partition)", quick_sort_three_way),
  "introsort": ("Introsort", introsort),
  "timsort": ("Built-in sorted() (Timsort)", timsort_builtin),
  "merge": ("Merge Sort", merge_sort),
  "heap": ("Heap Sort", heap_sort),
}

# Metrike koje za dati algoritam nemaju smisla vracaju se kao null.
NOT_APPLICABLE_METRICS = {
  "timsort": ("swaps", "partitions", "max_recursion_depth"),
  "merge": ("swaps", "partitions"),
  "heap": ("partitions", "max_recursion_depth"),
}


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
  detail = exc.detail
  if isinstance(detail, dict) and "type" in detail and "message" in detail:
    error = detail
  else:
    error = {"type": "HTTPException", "message": str(detail)}
  return JSONResponse(status_code=exc.status_code, content={"error": error})


def _fail(status: int, exception_type: str, message: str):
  raise HTTPException(status_code=status, detail={
    "type": exception_type,
    "message": message,
  })


async def _read_json(request: Request, max_bytes: int):
  # Streaming ogranicenje: odbacuje i zahtjeve bez Content-Length headera.
  raw = bytearray()
  async for chunk in request.stream():
    if len(raw) + len(chunk) > max_bytes:
      _fail(413, "PayloadTooLarge", f"JSON body smije imati najvise {max_bytes} bajtova.")
    raw.extend(chunk)

  try:
    return json.loads(raw)
  except (UnicodeDecodeError, json.JSONDecodeError) as exc:
    _fail(400, "InvalidJSON", f"Neispravan JSON: {exc}")


async def _read_array(request: Request) -> list[int]:
  data = await _read_json(request, MAX_BODY_BYTES)

  if not isinstance(data, list):
    _fail(422, "ValidationError", "Body mora biti JSON niz cijelih brojeva.")
  if len(data) > MAX_ITEMS:
    _fail(413, "ArrayTooLarge", f"Niz smije imati najvise {MAX_ITEMS} elemenata.")
  # bool je u Pythonu podtip int-a; ovdje ga namjerno odbijamo.
  if any(type(x) is not int for x in data):
    _fail(422, "ValidationError", "Svi elementi moraju biti cijeli brojevi (bez bool vrijednosti).")
  return data


def _valid_key(value) -> bool:
  # Kljuc je tekst (do MAX_KEY_LENGTH znakova) ili cijeli broj (bez bool).
  if type(value) is int:
    return True
  return isinstance(value, str) and len(value) <= MAX_KEY_LENGTH


async def _read_objects(request: Request, key: str) -> tuple[list, str | None]:
  """Cita niz objekata (JSON objekti s poljem `key`) ili niz tekstova.

  Vraca (niz, ime polja); za niz tekstova ime polja je None.
  """
  data = await _read_json(request, MAX_OBJECT_BODY_BYTES)
  if not isinstance(data, list):
    _fail(422, "ValidationError", "Body mora biti JSON niz objekata ili tekstova.")
  if len(data) > MAX_ITEMS:
    _fail(413, "ArrayTooLarge", f"Niz smije imati najvise {MAX_ITEMS} elemenata.")
  if all(isinstance(x, str) for x in data):
    if any(len(x) > MAX_KEY_LENGTH for x in data):
      _fail(422, "ValidationError", f"Tekst smije imati najvise {MAX_KEY_LENGTH} znakova.")
    return data, None
  if not all(isinstance(x, dict) for x in data):
    _fail(422, "ValidationError", "Svi elementi moraju biti JSON objekti (ili svi tekstovi).")
  if any(key not in x for x in data):
    _fail(422, "ValidationError", f"Svaki objekat mora imati polje '{key}'.")
  values = [x[key] for x in data]
  if not all(_valid_key(v) for v in values):
    _fail(422, "ValidationError",
          f"Polje '{key}' mora biti tekst (najvise {MAX_KEY_LENGTH} znakova) ili cijeli broj.")
  # Tekst i broj se ne mogu porediti, pa mijesanje nije dozvoljeno.
  if len({type(v) for v in values}) > 1:
    _fail(422, "ValidationError", f"Polje '{key}' mora biti istog tipa u svim objektima.")
  return data, key


def _limit_worker_memory():
  # resource nije dostupna na Windowsu. RLIMIT_AS ogranicava virtualnu memoriju.
  try:
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (MAX_WORKER_MEMORY_BYTES, MAX_WORKER_MEMORY_BYTES))
  except (ImportError, AttributeError, OSError, ValueError):
    pass


def _sort_worker(connection: Connection, key: str, array: list,
                 objects: dict | None = None):
  # objects = None za niz brojeva; inace {"field": ime polja ili None, "collation": ...}.
  try:
    _limit_worker_memory()
    _, algorithm = ALGORITHMS[key]
    metrics = SortMetrics()
    if objects is not None:
      # Kljuc za poredjenje se racuna jednom po objektu (ulazi u izmjereno vrijeme ispod).
      array_in = array

    tracemalloc.start()
    start = time.perf_counter()
    try:
      if objects is not None:
        array = wrap(array_in, objects["field"], objects["collation"])
      if key == "randomized":
        result = algorithm(array, metrics)
      else:
        result = algorithm(array, 0, len(array) - 1, metrics)
      if objects is not None:
        result = unwrap(result)
      elapsed_ms = (time.perf_counter() - start) * 1000
      _, peak_bytes = tracemalloc.get_traced_memory()
    finally:
      tracemalloc.stop()

    metric_values = metrics.to_dict()
    for name in NOT_APPLICABLE_METRICS.get(key, ()):
      metric_values[name] = None

    connection.send({
      "ok": True,
      "result": result,
      "metrics": {
        "execution_time_ms": round(elapsed_ms, 3),
        **metric_values,
        "peak_memory_bytes": peak_bytes,
      },
    })
  except BaseException as exc:
    # Samo trazeni algoritamski poziv se izvrsava u izolovanom procesu.
    with suppress(Exception):
      connection.send({
        "ok": False,
        "error": {"type": type(exc).__name__, "message": str(exc) or repr(exc)},
      })
  finally:
    connection.close()


def _run_in_process(key: str, array: list, objects: dict | None = None) -> dict:
  parent, child = _ctx.Pipe(duplex=False)
  process = _ctx.Process(target=_sort_worker, args=(child, key, array, objects), daemon=True)
  try:
    process.start()
    child.close()
    # Ukupan timeout ukljucuje i pokretanje child procesa i import modula.
    if not parent.poll(SORT_TIMEOUT_SECONDS):
      if process.is_alive():
        _fail(504, "SortTimeout", f"Sortiranje je prekoracilo limit od {SORT_TIMEOUT_SECONDS} s.")
      _fail(500, "WorkerExited", f"Proces je zavrsio bez odgovora (exit code: {process.exitcode}).")

    try:
      payload = parent.recv()
    except EOFError:
      _fail(500, "WorkerExited", "Proces je prekinut bez slanja rezultata (moguce ogranicenje memorije).")
    if not payload["ok"]:
      error = payload["error"]
      code = 422 if error["type"] == "RecursionError" else 500
      _fail(code, error["type"], error["message"])
    return payload
  finally:
    parent.close()
    child.close()
    if process.pid is not None:
      if process.is_alive():
        process.terminate()
      process.join(timeout=0.5)
      if process.is_alive():
        process.kill()
        process.join(timeout=0.5)
      process.close()


async def _sort(request: Request, key: str, objects: dict | None = None):
  if objects is None:
    array = await _read_array(request)
  else:
    array, field = await _read_objects(request, objects["field"])
    objects = {**objects, "field": field}
  # Brzo vrati 503 kad su sva mjesta zauzeta, umjesto cekanja u redu.
  try:
    await asyncio.wait_for(_slots.acquire(), timeout=0.01)
  except asyncio.TimeoutError:
    _fail(503, "ServerBusy", "Server trenutno izvrsava maksimalan broj sortiranja. Pokusajte ponovo.")

  try:
    payload = await asyncio.to_thread(_run_in_process, key, array, objects)
    response = {
      "algorithm": ALGORITHMS[key][0],
      "input_size": len(array),
    }
    if objects is not None:
      response["sort_key"] = objects["field"]
      response["collation"] = objects["collation"]
    response["result"] = payload["result"]
    response["metrics"] = payload["metrics"]
    return response
  finally:
    _slots.release()


@app.post("/sort/randomized")
async def sort_with_randomized_quick_sort(request: Request):
  return await _sort(request, "randomized")


@app.post("/sort/randomized/lomuto")
async def sort_with_randomized_quick_sort_lomuto(request: Request):
  return await _sort(request, "lomuto")


@app.post("/sort/randomized/hoare")
async def sort_with_randomized_quick_sort_hoare(request: Request):
  return await _sort(request, "hoare")


@app.post("/sort/last")
async def sort_with_quick_sort_last(request: Request):
  return await _sort(request, "last")


@app.post("/sort/median-of-3")
async def sort_with_quick_sort_median_of_3(request: Request):
  return await _sort(request, "median")


@app.post("/sort/randomized/fixed-seed")
async def sort_with_quick_sort_fixed_seed(request: Request):
  return await _sort(request, "fixed-seed")


@app.post("/sort/randomized/three-way")
async def sort_with_quick_sort_three_way(request: Request):
  return await _sort(request, "three-way")


@app.post("/sort/introsort")
async def sort_with_introsort(request: Request):
  return await _sort(request, "introsort")


@app.post("/sort/reference/timsort")
async def sort_with_timsort(request: Request):
  return await _sort(request, "timsort")


@app.post("/sort/reference/merge")
async def sort_with_merge_sort(request: Request):
  return await _sort(request, "merge")


@app.post("/sort/reference/heap")
async def sort_with_heap_sort(request: Request):
  return await _sort(request, "heap")


# ---------------------------------------------------------------- nizovi objekata
# POST /sort/objects/{algoritam}?key=naziv&collation=bs
# Body: niz JSON objekata koji imaju polje `key` (tekst ili cijeli broj), ili niz tekstova.
# algoritam: randomized, lomuto, hoare, last, median, fixed-seed, three-way, introsort,
#            timsort, merge, heap

@app.post("/sort/objects/{algorithm}")
async def sort_objects(algorithm: str, request: Request, key: str = KLJUC,
                       collation: str = "unicode"):
  if algorithm not in ALGORITHMS:
    _fail(404, "UnknownAlgorithm", f"Nepoznat algoritam '{algorithm}'. Dostupni: {', '.join(ALGORITHMS)}.")
  if collation not in COLLATIONS:
    _fail(422, "ValidationError", f"collation mora biti jedno od: {', '.join(COLLATIONS)}.")
  return await _sort(request, algorithm, {"field": key, "collation": collation})
