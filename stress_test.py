"""Stress test i napad na sort endpointe FastAPI servera.

Pokretanje (server mora raditi u drugom terminalu):
  python -m uvicorn main:app
  python stress_test.py                                  # nizovi objekata iz stvarnog skupa (kljuc: naziv)
  python stress_test.py --requests 1 --skip-flood        # brza provjera
  python stress_test.py --collation bs                   # kljuc po bosanskoj abecedi
  python stress_test.py --data numbers                   # nizovi cijelih brojeva (poredjenje)

Faze:
  1. mjerenje   - svaki endpoint x svaki niz, X zahtjeva jedan po jedan
  2. zagusenje  - napadaci salju bez prestanka N sekundi + "normalan korisnik"
  3. granice    - prevelik niz, neispravan JSON, pogresan tip

Rezultati: reports/<datum-vrijeme>/report.md, results.csv, summary.json
Napad se izvodi iskljucivo na vlastitom serveru (localhost).
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import json
import math
import random
import statistics
import sys
import time
from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path

import httpx

from inputs import GENERATORS, object_generators
from records import KLJUC, make_real_records, real_keys, reference_sort

# (kljuc, putanja, grupa). Grupa odvaja rekurzivne algoritme od nerekurzivnih.
ENDPOINTS = [
  ("randomized", "/sort/randomized", "recursive"),
  ("lomuto", "/sort/randomized/lomuto", "recursive"),
  ("hoare", "/sort/randomized/hoare", "recursive"),
  ("last", "/sort/last", "recursive"),
  ("median-of-3", "/sort/median-of-3", "recursive"),
  ("fixed-seed", "/sort/randomized/fixed-seed", "recursive"),
  ("three-way", "/sort/randomized/three-way", "recursive"),
  ("introsort", "/sort/introsort", "recursive"),
  ("merge", "/sort/reference/merge", "recursive"),
  ("timsort", "/sort/reference/timsort", "non-recursive"),
  ("heap", "/sort/reference/heap", "non-recursive"),
]
REFERENCE_KEYS = ["timsort", "merge", "heap"]
METRIC_NAMES = ["comparisons", "swaps", "partitions", "max_recursion_depth", "peak_memory_bytes"]
NORMAL_CLIENT_SIZE = 100
# Ime algoritma u putanji /sort/objects/<ime> za svaki endpoint iznad.
OBJECT_ALGORITHM = {
  "randomized": "randomized", "lomuto": "lomuto", "hoare": "hoare", "last": "last",
  "median-of-3": "median", "fixed-seed": "fixed-seed", "three-way": "three-way",
  "introsort": "introsort", "merge": "merge", "timsort": "timsort", "heap": "heap",
}


def endpoints_for(data: str, collation: str) -> list[tuple[str, str, str]]:
  if data == "numbers":
    return ENDPOINTS
  return [(key, f"/sort/objects/{OBJECT_ALGORITHM[key]}?key={KLJUC}&collation={collation}", group)
          for key, _, group in ENDPOINTS]


def expected_order(array: list, data: str, collation: str) -> list:
  # Ocekivani rezultat: za brojeve sortiran niz, za objekte sortiran niz kljuceva.
  if data == "numbers":
    return sorted(array)
  return reference_sort(array, KLJUC, collation)


def result_order(result: list, data: str) -> list:
  if data == "numbers":
    return result
  return [o.get(KLJUC) if isinstance(o, dict) else o for o in result]


@dataclass
class Record:
  phase: str
  endpoint: str
  input: str
  n: int
  status: int | None = None
  ok: bool = False
  correct: bool | None = None
  client_ms: float = 0.0
  server_ms: float | None = None
  comparisons: int | None = None
  swaps: int | None = None
  partitions: int | None = None
  max_recursion_depth: int | None = None
  peak_memory_bytes: int | None = None
  error_type: str | None = None
  error_message: str | None = None


async def send(client: httpx.AsyncClient, phase: str, endpoint: str, path: str,
               input_name: str, array: list | None, raw_body: bytes | None = None,
               expected: list | None = None, data_kind: str = "numbers") -> Record:
  """Salje jedan zahtjev. Nikad ne baca izuzetak; svaka greska postaje Record.

  expected = ocekivani poredak (sortiran niz ili sortirani kljucevi objekata).
  """
  body = raw_body if raw_body is not None else json.dumps(array).encode()
  n = len(array) if isinstance(array, list) else 0
  record = Record(phase=phase, endpoint=endpoint, input=input_name, n=n)
  start = time.perf_counter()
  try:
    response = await client.post(path, content=body, headers={"Content-Type": "application/json"})
    record.client_ms = (time.perf_counter() - start) * 1000
    record.status = response.status_code
    try:
      data = response.json()
    except ValueError:
      data = None

    if response.status_code == 200 and isinstance(data, dict) and "metrics" in data:
      record.ok = True
      metrics = data["metrics"]
      record.server_ms = metrics.get("execution_time_ms")
      for name in METRIC_NAMES:
        setattr(record, name, metrics.get(name))
      if isinstance(array, list):
        if expected is not None:
          record.correct = result_order(data.get("result") or [], data_kind) == expected
        elif all(isinstance(x, int) for x in array):
          record.correct = data.get("result") == sorted(array)
    else:
      error = data.get("error") if isinstance(data, dict) else None
      if isinstance(error, dict):
        record.error_type = error.get("type")
        record.error_message = error.get("message")
      else:
        record.error_type = f"HTTP{response.status_code}"
        record.error_message = response.text[:200]
  except httpx.TimeoutException as exc:
    record.client_ms = (time.perf_counter() - start) * 1000
    record.error_type = "ClientTimeout"
    record.error_message = str(exc) or "Server nije odgovorio na vrijeme."
  except httpx.HTTPError as exc:
    # Npr. ConnectError ako server nije pokrenut ili je pao.
    record.client_ms = (time.perf_counter() - start) * 1000
    record.error_type = type(exc).__name__
    record.error_message = str(exc) or repr(exc)
  return record


# ---------------------------------------------------------------- faze

async def phase_measure(client, endpoints, arrays, repeats, expected=None,
                        data_kind="numbers") -> list[Record]:
  records = []
  total = len(endpoints) * len(arrays)
  done = 0
  expected = expected or {}
  for key, path, _ in endpoints:
    for input_name, array in arrays.items():
      for _ in range(repeats):
        records.append(await send(client, "measure", key, path, input_name, array,
                                  expected=expected.get(input_name), data_kind=data_kind))
      done += 1
      last = records[-1]
      status = "ok" if last.ok else last.error_type
      print(f"  [{done:3}/{total}] {key:12} {input_name:16} {status}")
  return records


def worst_input(records: list[Record], endpoint: str) -> str:
  # Niz koji je endpointu bio najtezi: prvo onaj na kojem pada, pa najsporiji.
  own = [r for r in records if r.endpoint == endpoint]
  failed = [r for r in own if not r.ok]
  if failed:
    return max(failed, key=lambda r: r.client_ms).input
  return max(own, key=lambda r: r.server_ms or 0).input


async def phase_flood(client, endpoints, arrays, measure_records, flood_seconds,
                      attackers, attack_interval, rng, data_kind="numbers") -> list[Record]:
  records = []
  if data_kind == "numbers":
    normal_array = [rng.randint(0, 1000) for _ in range(NORMAL_CLIENT_SIZE)]
  else:
    normal_array = make_real_records(real_keys(NORMAL_CLIENT_SIZE, rng))
  for key, path, _ in endpoints:
    attack_input = worst_input(measure_records, key)
    attack_array = arrays[attack_input]

    # Osnovna linija: normalan korisnik bez napada.
    for _ in range(3):
      records.append(await send(client, "baseline", key, path, "normal-client", normal_array))

    deadline = time.perf_counter() + flood_seconds

    # Napad algoritamskom slozenoscu ne treba mnogo zahtjeva: svaki napadac
    # posalje zahtjev, saceka odgovor i `attack_interval` sekundi, pa ponovi.
    async def attacker():
      results = []
      while time.perf_counter() < deadline:
        results.append(await send(client, "flood", key, path, attack_input, attack_array))
        await asyncio.sleep(attack_interval)
      return results

    async def normal_client():
      results = []
      while time.perf_counter() < deadline:
        results.append(await send(client, "during-flood", key, path, "normal-client", normal_array))
        await asyncio.sleep(0.2)
      return results

    normal_task = asyncio.create_task(normal_client())
    attack_batches = await asyncio.gather(*(attacker() for _ in range(attackers)))
    normal_results = await normal_task
    attack_results = [r for batch in attack_batches for r in batch]
    records.extend(attack_results)
    records.extend(normal_results)

    statuses = {}
    for r in attack_results:
      label = "200" if r.ok else (r.error_type or "?")
      statuses[label] = statuses.get(label, 0) + 1
    normal_ok = sum(1 for r in normal_results if r.ok)
    print(f"  {key:12} napad '{attack_input}': {statuses} | normalan korisnik {normal_ok}/{len(normal_results)} uspjesno")
  return records


async def phase_limits(client, size, rng) -> list[Record]:
  path = "/sort/introsort"
  too_large = [rng.randint(0, 1000) for _ in range(max(size, 3000) + 2000)]
  return [
    await send(client, "limits", "introsort", path, "too-large", too_large),
    await send(client, "limits", "introsort", path, "invalid-json", None, raw_body=b"[1, 2,"),
    await send(client, "limits", "introsort", path, "not-integers", ["a", 1.5, True]),
    await send(client, "limits", "introsort", path, "not-a-list", None, raw_body=b'{"numbers": [1]}'),
  ]


# ---------------------------------------------------------------- izvjestaj

def percentile(values: list[float], p: float) -> float:
  ordered = sorted(values)
  index = max(0, math.ceil(p / 100 * len(ordered)) - 1)
  return ordered[index]


def fmt(value, digits: int = 1) -> str:
  if value is None:
    return "n/a"
  if isinstance(value, float):
    return f"{value:,.{digits}f}"
  return f"{value:,}"


def summarize(records: list[Record]) -> dict:
  """Statistika po (endpoint, niz) za fazu mjerenja."""
  groups: dict[tuple[str, str], list[Record]] = {}
  for r in records:
    groups.setdefault((r.endpoint, r.input), []).append(r)

  summary = {}
  for (endpoint, input_name), rs in groups.items():
    ok = [r for r in rs if r.ok]
    errors: dict[str, int] = {}
    for r in rs:
      if not r.ok:
        errors[r.error_type or "?"] = errors.get(r.error_type or "?", 0) + 1
    entry = {
      "requests": len(rs),
      "success": len(ok),
      "incorrect": sum(1 for r in ok if r.correct is False),
      "errors": errors,
      "client_ms_mean": statistics.mean(r.client_ms for r in rs),
      "server_ms_median": statistics.median(r.server_ms for r in ok) if ok else None,
      "server_ms_p95": percentile([r.server_ms for r in ok], 95) if ok else None,
    }
    for name in METRIC_NAMES:
      values = [getattr(r, name) for r in ok if getattr(r, name) is not None]
      entry[name] = round(statistics.mean(values)) if values else None
    summary[f"{endpoint}|{input_name}"] = entry
  return summary


def vulnerability_findings(summary: dict, n: int) -> list[tuple[str, str, str]]:
  findings = []
  # Teorija (Predavanje 2): prosjecan QuickSort radi ~1,39 n log2 n poredjenja.
  expected = 1.39 * n * math.log2(max(n, 2))
  quadratic_threshold = n * n / 8
  degraded_threshold = 5 * expected
  for key, entry in summary.items():
    endpoint, input_name = key.split("|")
    comparisons = entry["comparisons"]
    if entry["success"] < entry["requests"]:
      reason = ", ".join(f"{t} x{c}" for t, c in entry["errors"].items())
      findings.append((endpoint, input_name, f"pao: {reason}"))
    elif comparisons and comparisons > quadratic_threshold:
      findings.append((endpoint, input_name, f"kvadratno: {comparisons:,} poredjenja"))
    elif comparisons and comparisons > degraded_threshold:
      findings.append((endpoint, input_name,
                       f"degradirano: {comparisons:,} poredjenja ({comparisons / expected:.0f}x od 1,39 n log2 n)"))
    if entry["incorrect"]:
      findings.append((endpoint, input_name, f"NETACAN rezultat x{entry['incorrect']}"))
  return findings


def metrics_table(summary, endpoints, input_names, columns) -> list[str]:
  header = ["Endpoint", "Niz", "Uspjeh", "Server ms (med)", "Server ms (p95)", "Klijent ms"]
  header += [label for _, label in columns] + ["Greske"]
  lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
  for key, _, _ in endpoints:
    for input_name in input_names:
      entry = summary.get(f"{key}|{input_name}")
      if not entry:
        continue
      errors = ", ".join(f"{t} x{c}" for t, c in entry["errors"].items()) or "-"
      row = [key, input_name, f"{entry['success']}/{entry['requests']}",
             fmt(entry["server_ms_median"], 2), fmt(entry["server_ms_p95"], 2),
             fmt(entry["client_ms_mean"])]
      row += [fmt(entry[name]) for name, _ in columns]
      row.append(errors)
      lines.append("| " + " | ".join(row) + " |")
  return lines


def reference_table(summary, endpoints, input_names) -> list[str]:
  # Omjer medijana serverskog vremena: >1 znaci sporiji od referentnog.
  header = ["Endpoint", "Niz"] + [f"vs {ref}" for ref in REFERENCE_KEYS]
  lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
  for key, _, _ in endpoints:
    if key in REFERENCE_KEYS:
      continue
    for input_name in input_names:
      entry = summary.get(f"{key}|{input_name}")
      if not entry:
        continue
      row = [key, input_name]
      for ref in REFERENCE_KEYS:
        ref_entry = summary.get(f"{ref}|{input_name}")
        if entry["server_ms_median"] is None:
          row.append("pao")
        elif not ref_entry or not ref_entry["server_ms_median"]:
          row.append("n/a")
        else:
          row.append(f"{entry['server_ms_median'] / ref_entry['server_ms_median']:.1f}x")
      lines.append("| " + " | ".join(row) + " |")
  return lines


def flood_table(records: list[Record], endpoints) -> list[str]:
  header = ["Endpoint", "Napadacki niz", "Napad: statusi", "Normalan korisnik bez napada (ms)",
            "Normalan korisnik tokom napada", "Tokom napada (ms, med)"]
  lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
  for key, _, _ in endpoints:
    flood = [r for r in records if r.endpoint == key and r.phase == "flood"]
    if not flood:
      continue
    baseline = [r.client_ms for r in records if r.endpoint == key and r.phase == "baseline" and r.ok]
    during = [r for r in records if r.endpoint == key and r.phase == "during-flood"]
    during_ok = [r.client_ms for r in during if r.ok]
    statuses: dict[str, int] = {}
    for r in flood:
      label = "200" if r.ok else (r.error_type or "?")
      statuses[label] = statuses.get(label, 0) + 1
    lines.append("| " + " | ".join([
      key, flood[0].input, ", ".join(f"{s} x{c}" for s, c in statuses.items()),
      fmt(statistics.median(baseline)) if baseline else "n/a",
      f"{len(during_ok)}/{len(during)} uspjesno",
      fmt(statistics.median(during_ok)) if during_ok else "n/a",
    ]) + " |")
  return lines


EXPECTED_LIMITS = {
  "too-large": "ArrayTooLarge",
  "invalid-json": "InvalidJSON",
  "not-integers": "ValidationError",
  "not-a-list": "ValidationError",
}


def build_report(args, endpoints, input_names, records, summary, findings, alive) -> str:
  recursive = [e for e in endpoints if e[2] == "recursive"]
  non_recursive = [e for e in endpoints if e[2] == "non-recursive"]
  all_columns = [("comparisons", "Poredjenja"), ("swaps", "Zamjene"), ("partitions", "Particije"),
                 ("max_recursion_depth", "Dubina"), ("peak_memory_bytes", "Memorija (B)")]
  flat_columns = [("comparisons", "Poredjenja"), ("swaps", "Zamjene"), ("peak_memory_bytes", "Memorija (B)")]

  out = [
    "# Izvjestaj: stress test sort endpointa",
    "",
    f"- Vrijeme: {datetime.now():%Y-%m-%d %H:%M:%S}",
    f"- Server: {args.url}",
    f"- Velicina niza: n = {args.size}; zahtjeva po kombinaciji: {args.requests}; "
    f"zagusenje: {0 if args.skip_flood else args.flood_seconds} s po endpointu, {args.attackers} napadaca, "
    f"pauza {args.attack_interval} s",
    f"- Seed za slucajne nizove: {args.seed}",
    f"- Podaci: {'brojevi' if args.data == 'numbers' else f'objekti (kljuc: {KLJUC}, izvor: {args.keys}, poredak: {args.collation})'}",
    f"- Server ziv nakon testa: {'DA' if alive else 'NE'}",
    "",
    "Server ms je vrijeme samog sortiranja (`execution_time_ms`); klijent ms ukljucuje mrezu,",
    "pokretanje procesa na serveru i cekanje. Metrike su prosjek uspjesnih zahtjeva.",
    "",
    "## A. Rekurzivni algoritmi",
    "",
    *metrics_table(summary, recursive, input_names, all_columns),
    "",
    "## B. Nerekurzivni algoritmi (sorted/Timsort, HeapSort)",
    "",
    "Particije i dubina rekurzije za njih nemaju smisla (server vraca null), pa su izostavljene.",
    "",
    *metrics_table(summary, non_recursive, input_names, flat_columns),
    "",
    "## C. Poredjenje s referentnim algoritmima",
    "",
    "Omjer medijana serverskog vremena. 2.0x znaci dva puta sporiji od referentnog, 0.5x dva puta brzi.",
    "Napomena: Timsort broji poredjenja kroz Python omotac, pa je njegovo vrijeme vece od stvarnog `sorted()`.",
    "",
    *reference_table(summary, endpoints, input_names),
    "",
  ]

  if not args.skip_flood:
    out += [
      "## D. Zagusenje",
      "",
      f"Svaki endpoint napada {args.attackers} napadaca nizom koji mu je u fazi mjerenja bio najtezi;",
      f"svaki nakon odgovora ceka {args.attack_interval} s i salje ponovo. Normalan korisnik za to",
      "vrijeme salje male nizove (n = 100) svakih 0,2 s.",
      "ServerBusy (503) znaci da je server odbio zahtjev jer su sva mjesta za sortiranje zauzeta.",
      "",
      *flood_table(records, endpoints),
      "",
    ]

  limits = [r for r in records if r.phase == "limits"]
  out += ["## E. Granice servera", "", "| Test | Ocekivano | Dobijeno | Status | Rezultat |", "|---|---|---|---|---|"]
  for r in limits:
    expected = EXPECTED_LIMITS[r.input]
    passed = r.error_type == expected
    out.append(f"| {r.input} | {expected} | {r.error_type or 'uspjeh'} | {r.status} | {'OK' if passed else 'NIJE OK'} |")
  out.append("")

  out += ["## Zakljucci", ""]
  vulnerable = sorted({f[0] for f in findings})
  resistant = [key for key, _, _ in endpoints if key not in vulnerable]
  if findings:
    out += ["**RANJIVI** (pali, kvadratni ili vise od 5x sporiji od teorije na barem jednom nizu):", ""]
    for endpoint in vulnerable:
      details = "; ".join(f"{i}: {why}" for e, i, why in findings if e == endpoint)
      out.append(f"- **{endpoint}**: {details}")
    out.append("")
  out += [f"**Izdrzali sve nizove:** {', '.join(resistant) or 'nijedan'}", ""]
  return "\n".join(out)


# ---------------------------------------------------------------- main

async def main_async(args) -> int:
  rng = random.Random(args.seed)
  endpoints = [e for e in endpoints_for(args.data, args.collation) if not args.only or e[0] in args.only]
  if not endpoints:
    print(f"Nijedan endpoint ne odgovara --only. Dostupni: {', '.join(e[0] for e in ENDPOINTS)}")
    return 2

  timeout = httpx.Timeout(args.timeout)
  limits = httpx.Limits(max_connections=args.attackers + 5)
  async with httpx.AsyncClient(base_url=args.url, timeout=timeout, limits=limits) as client:
    probe = await send(client, "probe", "introsort", "/sort/introsort", "probe", [3, 1, 2])
    if not probe.ok:
      print(f"Server na {args.url} ne odgovara ({probe.error_type}: {probe.error_message}).")
      print("Pokreni ga u drugom terminalu:  python -m uvicorn main:app")
      return 1

    print(f"Generisem nizove (n = {args.size}, podaci: {args.data})...")
    generators = GENERATORS if args.data == "numbers" else object_generators(args.collation, args.keys)
    arrays = {}
    for name, (generator, _) in generators.items():
      start = time.perf_counter()
      arrays[name] = generator(args.size, random.Random(args.seed))
      print(f"  {name:16} {time.perf_counter() - start:.1f} s")
    input_names = list(arrays)
    expected = {name: expected_order(array, args.data, args.collation) for name, array in arrays.items()}

    print(f"\n[1/3] Mjerenje: {len(endpoints)} endpointa x {len(arrays)} nizova x {args.requests} zahtjeva")
    records = await phase_measure(client, endpoints, arrays, args.requests, expected, args.data)
    measure_records = list(records)

    if not args.skip_flood:
      print(f"\n[2/3] Zagusenje: {args.flood_seconds} s po endpointu, {args.attackers} napadaca, "
            f"pauza {args.attack_interval} s")
      records += await phase_flood(client, endpoints, arrays, measure_records,
                                   args.flood_seconds, args.attackers, args.attack_interval, rng,
                                   args.data)
    else:
      print("\n[2/3] Zagusenje preskoceno (--skip-flood)")

    print("\n[3/3] Granice servera")
    records += await phase_limits(client, args.size, rng)

    alive = (await send(client, "probe", "introsort", "/sort/introsort", "probe", [3, 1, 2])).ok

  summary = summarize(measure_records)
  findings = vulnerability_findings(summary, args.size)
  report = build_report(args, endpoints, input_names, records, summary, findings, alive)

  out_dir = Path(args.out) / datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
  out_dir.mkdir(parents=True, exist_ok=True)
  (out_dir / "report.md").write_text(report, encoding="utf-8")
  with open(out_dir / "results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(asdict(records[0]).keys()))
    writer.writeheader()
    writer.writerows(asdict(r) for r in records)
  (out_dir / "summary.json").write_text(json.dumps({
    "config": vars(args),
    "server_alive": alive,
    "measure": summary,
    "findings": [{"endpoint": e, "input": i, "reason": why} for e, i, why in findings],
  }, indent=2, ensure_ascii=False), encoding="utf-8")

  print("\n=== Sazetak ===")
  print(f"Server ziv nakon testa: {'DA' if alive else 'NE'}")
  for endpoint in sorted({f[0] for f in findings}):
    inputs_failed = [i for e, i, _ in findings if e == endpoint]
    print(f"  RANJIV  {endpoint:12} {', '.join(inputs_failed)}")
  resistant = [k for k, _, _ in endpoints if k not in {f[0] for f in findings}]
  print(f"  Izdrzali: {', '.join(resistant) or 'nijedan'}")
  print(f"\nIzvjestaj: {out_dir / 'report.md'}")
  return 0


def parse_args() -> argparse.Namespace:
  parser = argparse.ArgumentParser(description="Stress test i napad na sort endpointe.")
  parser.add_argument("--url", default="http://127.0.0.1:8000", help="adresa servera")
  parser.add_argument("--requests", type=int, default=5, help="zahtjeva po (endpoint, niz) u fazi mjerenja")
  parser.add_argument("--flood-seconds", type=float, default=10.0, help="koliko sekundi traje napad na svaki endpoint")
  parser.add_argument("--attackers", type=int, default=2, help="broj napadaca koji salju istovremeno")
  parser.add_argument("--attack-interval", type=float, default=0.0,
                      help="pauza napadaca nakon svakog odgovora (s)")
  parser.add_argument("--size", type=int, default=3000, help="velicina niza (server prima najvise 3000)")
  parser.add_argument("--only", nargs="+", help="samo navedeni endpointi, npr. --only last introsort")
  parser.add_argument("--skip-flood", action="store_true", help="preskoci fazu zagusenja")
  parser.add_argument("--timeout", type=float, default=30.0, help="timeout jednog zahtjeva na klijentu (s)")
  parser.add_argument("--seed", type=int, default=2026, help="seed za slucajne nizove (ponovljivost)")
  parser.add_argument("--out", default="reports", help="folder za izvjestaje")
  parser.add_argument("--data", choices=["objects", "numbers"], default="objects",
                      help="niz objekata s tekstualnim kljucem (podrazumijevano) ili niz brojeva")
  parser.add_argument("--keys", choices=["real", "synthetic"], default="real",
                      help="stvarni nazivi iz data/realni_skup.csv ili generisana korisnicka imena")
  parser.add_argument("--collation", choices=["unicode", "bs"], default="unicode",
                      help="poredak tekstualnog kljuca za --data objects")
  return parser.parse_args()


if __name__ == "__main__":
  sys.exit(asyncio.run(main_async(parse_args())))
