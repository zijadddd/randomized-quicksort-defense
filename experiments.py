"""Eksperimenti bez servera na nizovima objekata: rast broja poredjenja, uloga slucajnosti, poredjenje s brojevima.

Pokretanje:
  python experiments.py              # svi eksperimenti (~5 min), rezultati u results/
  python experiments.py --quick      # manji n, za provjeru

Algoritmi se pozivaju direktno (bez HTTP-a), pa su mjerenja ista kao u algorithms.py.
Izlaz:
  results/rast.csv          E1: poredjenja i vrijeme za n = 250 ... 4000 (nizovi objekata)
  results/n3000.csv         E2: svi algoritmi x svi nizovi, n = 3000, objekti (oba poretka) i brojevi
  results/seed.csv          E3: 200 pokretanja na napadackom nizu za poznati seed
  results/fig*.png          grafovi za izvjestaj
"""
from __future__ import annotations

import argparse
import csv
import math
import random
import statistics
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.ticker  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from algorithms import (  # noqa: E402
  SortMetrics, heap_sort, introsort, merge_sort, quick_sort_fixed_seed, quick_sort_last_pivot,
  quick_sort_median_of_three, quick_sort_random_hoare, quick_sort_random_lomuto,
  quick_sort_three_way, randomized_quick_sort, timsort_builtin,
)
from inputs import GENERATORS, _run_with_deep_recursion, object_generators  # noqa: E402
from records import KLJUC, reference_sort, unwrap, wrap  # noqa: E402

ALGORITHMS = {
  "randomized": ("QS-Random (jednostavni)", None),
  "lomuto": ("QS-Random (Lomuto)", quick_sort_random_lomuto),
  "hoare": ("QS-Random (Hoare)", quick_sort_random_hoare),
  "last": ("QS-last", quick_sort_last_pivot),
  "median": ("QS-median-of-3", quick_sort_median_of_three),
  "fixed-seed": ("QS-Random (fiksni seed)", quick_sort_fixed_seed),
  "three-way": ("QS-Random (3-way)", quick_sort_three_way),
  "introsort": ("Introsort", introsort),
  "merge": ("MergeSort", merge_sort),
  "heap": ("HeapSort", heap_sort),
  "timsort": ("sorted() / Timsort", timsort_builtin),
}
INPUT_LABELS = {
  "random": "slučajan", "nearly-sorted": "skoro sortiran", "sorted": "sortiran", "reversed": "obrnut",
  "equal": "svi jednaki", "organ-pipe": "organ-pipe", "mcilroy-median3": "McIlroy (median-3)",
  "known-seed": "poznati seed", "few-unique": "15 različitih",
}
OUT = Path("results")


def expected_comparisons(n: int) -> float:
  # Prosjecan broj poredjenja randomiziranog QuickSorta: 2(n+1)H(n) - 4n ~ 1,39 n log2 n.
  harmonic = sum(1 / k for k in range(1, n + 1))
  return 2 * (n + 1) * harmonic - 4 * n


def run_once(name: str, array: list) -> tuple[SortMetrics, float, list]:
  """Jedno sortiranje kopije niza; vraca metrike, vrijeme (ms) i rezultat."""
  data = list(array)
  metrics = SortMetrics()
  out: dict = {}

  def work():
    start = time.perf_counter()
    if name == "randomized":
      result = randomized_quick_sort(data, metrics)
    else:
      result = ALGORITHMS[name][1](data, 0, len(data) - 1, metrics)
    out["ms"] = (time.perf_counter() - start) * 1000
    out["result"] = result

  _run_with_deep_recursion(work)
  return metrics, out["ms"], out["result"]


def measure(name: str, array: list, repeats: int, check) -> dict:
  comparisons, depths, times = [], [], []
  for _ in range(repeats):
    metrics, ms, result = run_once(name, array)
    assert check(result), f"{name}: netacan rezultat"
    comparisons.append(metrics.comparisons)
    depths.append(metrics.max_recursion_depth)
    times.append(ms)
  return {"comparisons": statistics.median(comparisons), "depth": max(depths),
          "ms": statistics.median(times)}


# ---------------------------------------------------------------- E1: rast s n

def experiment_growth(sizes: list[int], repeats: int, time_cap_ms: float) -> list[dict]:
  # Nizovi objekata iz stvarnog skupa (data/realni_skup.csv) sortirani po nazivu, Unicode poredak.
  inputs = ["random", "sorted", "equal", "mcilroy-median3", "known-seed"]
  generators = object_generators("unicode")
  rows = []
  skip: set[tuple[str, str]] = set()
  for n in sizes:
    arrays = {name: generators[name][0](n, random.Random(2026)) for name in inputs}
    for input_name, records in arrays.items():
      want = reference_sort(records, KLJUC, "unicode")
      array = wrap(records, KLJUC, "unicode")
      for alg in ALGORITHMS:
        if (alg, input_name) in skip:
          continue
        m = measure(alg, array, repeats, lambda r, w=want: [o[KLJUC] for o in unwrap(r)] == w)
        rows.append({"n": n, "input": input_name, "algorithm": alg, **m})
        if m["ms"] > time_cap_ms:   # sljedeci (veci) n bi trajao predugo
          skip.add((alg, input_name))
      print(f"  E1 n={n:5} {input_name}")
  return rows


def slopes(rows: list[dict]) -> dict[tuple[str, str], float]:
  # Nagib pravca kroz (log n, log poredjenja): ~1 za n log n, ~2 za kvadratno.
  out = {}
  groups: dict[tuple[str, str], list[tuple[int, float]]] = {}
  for r in rows:
    if r["n"] >= 1000:
      groups.setdefault((r["algorithm"], r["input"]), []).append((r["n"], r["comparisons"]))
  for key, pts in groups.items():
    if len(pts) >= 2:
      x = np.log([p[0] for p in pts])
      y = np.log([max(p[1], 1) for p in pts])
      out[key] = float(np.polyfit(x, y, 1)[0])
  return out


# ---------------------------------------------------------------- E2: n = 3000, brojevi i objekti

def experiment_n3000(n: int, repeats: int) -> list[dict]:
  rows = []
  datasets = [("objekti-unicode", "unicode"), ("objekti-bs", "bs"), ("brojevi", None)]
  for data_name, collation in datasets:
    if collation is None:
      arrays = {k: g(n, random.Random(2026)) for k, (g, _) in GENERATORS.items()}
    else:
      # napadacki nizovi se prave za poredak koji se koristi pri sortiranju
      arrays = {k: g(n, random.Random(2026)) for k, (g, _) in object_generators(collation).items()}
    for input_name, array in arrays.items():
      if collation is None:
        want = sorted(array)
        items, check = array, (lambda r, w=want: r == w)
      else:
        want = reference_sort(array, KLJUC, collation)
        items = wrap(array, KLJUC, collation)
        check = (lambda r, w=want: [o[KLJUC] for o in unwrap(r)] == w)
      for alg in ALGORITHMS:
        m = measure(alg, items, repeats, check)
        rows.append({"data": data_name, "n": n, "input": input_name, "algorithm": alg, **m})
      print(f"  E2 {data_name:15} {input_name}")
  return rows


# ---------------------------------------------------------------- E3: slucajnost i poznati seed

def experiment_seed(n: int, runs: int) -> list[dict]:
  records = object_generators("unicode")["known-seed"][0](n, random.Random(2026))
  attack = wrap(records, KLJUC, "unicode")
  rows = []
  for alg in ("fixed-seed", "lomuto", "introsort"):
    for i in range(runs if alg != "fixed-seed" else 5):
      metrics, ms, _ = run_once(alg, attack)
      rows.append({"algorithm": alg, "run": i, "comparisons": metrics.comparisons,
                   "depth": metrics.max_recursion_depth, "ms": ms})
  print(f"  E3 n={n}")
  return rows


# ---------------------------------------------------------------- grafovi

PLOT_ALGS = ["last", "median", "fixed-seed", "randomized", "lomuto", "three-way", "introsort", "heap"]
COLORS = {"last": "#C0392B", "median": "#E67E22", "fixed-seed": "#8E44AD", "randomized": "#7F8C8D",
          "lomuto": "#2D5A8C", "three-way": "#D4AC0D", "introsort": "#27AE60", "heap": "#34495E",
          "hoare": "#1ABC9C", "merge": "#95A5A6", "timsort": "#BDC3C7"}


def plot_growth(rows: list[dict]) -> None:
  inputs = ["random", "sorted", "equal", "mcilroy-median3", "known-seed"]
  fig, axes = plt.subplots(1, 5, figsize=(17, 4.2), sharey=True)
  ns = sorted({r["n"] for r in rows})
  xs = np.array(ns, dtype=float)
  for ax, input_name in zip(axes, inputs):
    for alg in PLOT_ALGS:
      pts = sorted((r["n"], r["comparisons"]) for r in rows if r["algorithm"] == alg and r["input"] == input_name)
      if pts:
        ax.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", ms=3.5, lw=1.6,
                color=COLORS[alg], label=ALGORITHMS[alg][0])
    ax.plot(xs, [expected_comparisons(int(n)) for n in xs], "k--", lw=1, label="1,39 n log₂ n")
    ax.plot(xs, xs * (xs - 1) / 2, "k:", lw=1, label="n(n−1)/2")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xticks(ns, [str(n) for n in ns], fontsize=8)
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_title(INPUT_LABELS[input_name], fontsize=11)
    ax.set_xlabel("n")
    ax.grid(True, which="both", alpha=0.25)
  axes[0].set_ylabel("broj poređenja")
  handles, labels = axes[0].get_legend_handles_labels()
  fig.legend(handles, labels, loc="lower center", ncol=5, fontsize=9, frameon=False)
  fig.tight_layout(rect=(0, 0.12, 1, 1))
  fig.savefig(OUT / "fig1_rast_poredjenja.png", dpi=170)
  plt.close(fig)


def plot_heatmap(rows: list[dict], data_name: str, fname: str, title: str) -> None:
  sub = [r for r in rows if r["data"] == data_name]
  inputs = [k for k in INPUT_LABELS if any(r["input"] == k for r in sub)]
  algs = list(ALGORITHMS)
  n = sub[0]["n"]
  base = expected_comparisons(n)
  grid = np.zeros((len(algs), len(inputs)))
  for r in sub:
    grid[algs.index(r["algorithm"]), inputs.index(r["input"])] = r["comparisons"] / base
  fig, ax = plt.subplots(figsize=(1.05 * len(inputs) + 2.6, 0.48 * len(algs) + 1.6))
  im = ax.imshow(np.log10(np.maximum(grid, 0.05)), cmap="RdYlGn_r", vmin=-0.5, vmax=2.5, aspect="auto")
  for i in range(len(algs)):
    for j in range(len(inputs)):
      v = grid[i, j]
      ax.text(j, i, f"{v:.1f}×" if v < 10 else f"{v:.0f}×", ha="center", va="center", fontsize=8.5,
              color="white" if v > 20 else "black")
  ax.set_xticks(range(len(inputs)), [INPUT_LABELS[k] for k in inputs], rotation=30, ha="right", fontsize=9)
  ax.set_yticks(range(len(algs)), [ALGORITHMS[a][0] for a in algs], fontsize=9)
  ax.set_title(title, fontsize=11)
  cbar = fig.colorbar(im, ax=ax, fraction=0.035)
  cbar.set_ticks([0, 1, 2]); cbar.set_ticklabels(["1×", "10×", "100×"])
  fig.tight_layout()
  fig.savefig(OUT / fname, dpi=170)
  plt.close(fig)


def plot_depth(rows: list[dict]) -> None:
  sub = [r for r in rows if r["data"] == "objekti-unicode"]
  inputs = ["random", "sorted", "equal", "mcilroy-median3", "known-seed"]
  algs = ["last", "median", "fixed-seed", "randomized", "lomuto", "hoare", "three-way", "introsort", "merge"]
  fig, ax = plt.subplots(figsize=(11, 4.2))
  width = 0.8 / len(inputs)
  for j, input_name in enumerate(inputs):
    vals = [next(r["depth"] for r in sub if r["algorithm"] == a and r["input"] == input_name) for a in algs]
    ax.bar(np.arange(len(algs)) + j * width, vals, width, label=INPUT_LABELS[input_name])
  n = sub[0]["n"]
  ax.axhline(2 * math.log2(n), color="k", ls="--", lw=1)
  ax.text(len(algs) - 0.6, 2 * math.log2(n) * 1.15, "2·log₂ n ≈ 23", fontsize=8.5, ha="right")
  ax.set_yscale("log")
  ax.set_xticks(np.arange(len(algs)) + 0.4 - width / 2, [ALGORITHMS[a][0] for a in algs], rotation=20, ha="right", fontsize=9)
  ax.set_ylabel(f"najveća dubina rekurzije (n = {n})")
  ax.legend(fontsize=8.5, ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.15), frameon=False)
  ax.grid(True, axis="y", alpha=0.25)
  fig.tight_layout()
  fig.savefig(OUT / "fig4_dubina_rekurzije.png", dpi=170)
  plt.close(fig)


def plot_key_cost(rows: list[dict]) -> None:
  algs = ["lomuto", "hoare", "three-way", "introsort", "merge", "heap", "timsort"]
  data = ["brojevi", "objekti-unicode", "objekti-bs"]
  labels = {"brojevi": "brojevi", "objekti-unicode": "objekti, Unicode poredak", "objekti-bs": "objekti, bosanska abeceda"}
  fig, ax = plt.subplots(figsize=(10, 3.9))
  width = 0.8 / len(data)
  for j, d in enumerate(data):
    vals = [next(r["ms"] for r in rows if r["data"] == d and r["algorithm"] == a and r["input"] == "random") for a in algs]
    ax.bar(np.arange(len(algs)) + j * width, vals, width, label=labels[d])
  ax.set_xticks(np.arange(len(algs)) + width, [ALGORITHMS[a][0] for a in algs], rotation=15, ha="right", fontsize=9)
  ax.set_ylabel("vrijeme sortiranja (ms), slučajan niz, n = 3000")
  ax.legend(fontsize=9, frameon=False)
  ax.grid(True, axis="y", alpha=0.25)
  fig.tight_layout()
  fig.savefig(OUT / "fig5_vrijeme_brojevi_objekti.png", dpi=170)
  plt.close(fig)


def plot_seed(rows: list[dict], n: int) -> None:
  fig, ax = plt.subplots(figsize=(9, 3.6))
  for alg, color in (("lomuto", "#2D5A8C"), ("introsort", "#27AE60")):
    vals = [r["comparisons"] for r in rows if r["algorithm"] == alg]
    ax.hist(vals, bins=30, alpha=0.75, color=color, label=f"{ALGORITHMS[alg][0]} ({len(vals)} pokretanja)")
  fixed = [r["comparisons"] for r in rows if r["algorithm"] == "fixed-seed"][0]
  ax.axvline(fixed, color="#8E44AD", lw=2)
  ax.text(fixed, ax.get_ylim()[1] * 0.9, f"  fiksni seed: {fixed:,} (svaki put isto)".replace(",", "."),
          color="#8E44AD", fontsize=9, ha="right")
  ax.axvline(expected_comparisons(n), color="k", ls="--", lw=1)
  ax.set_xscale("log")
  ax.set_xlabel(f"broj poređenja na napadačkom nizu za poznati seed (n = {n})")
  ax.set_ylabel("broj pokretanja")
  ax.legend(fontsize=9, frameon=False, loc="upper center")
  fig.tight_layout()
  fig.savefig(OUT / "fig6_poznati_seed.png", dpi=170)
  plt.close(fig)


def write_csv(path: Path, rows: list[dict]) -> None:
  with open(path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)


def main() -> None:
  parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
  parser.add_argument("--quick", action="store_true", help="manji n (provjera da sve radi)")
  args = parser.parse_args()
  OUT.mkdir(exist_ok=True)
  sizes = [125, 250, 500, 1000] if args.quick else [250, 500, 1000, 2000, 4000]
  n2 = 600 if args.quick else 3000
  repeats = 1 if args.quick else 3

  print("E1: rast broja poredjenja")
  growth = experiment_growth(sizes, repeats, time_cap_ms=15_000)
  write_csv(OUT / "rast.csv", growth)
  s = slopes(growth)
  with open(OUT / "nagibi.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["algorithm", "input", "nagib_log_log"])
    for (alg, inp), v in sorted(s.items()):
      w.writerow([alg, inp, round(v, 3)])
  plot_growth(growth)

  print("E2: svi nizovi, brojevi i objekti")
  rows = experiment_n3000(n2, repeats)
  write_csv(OUT / "n3000.csv", rows)
  plot_heatmap(rows, "objekti-unicode", "fig2_poredjenja_objekti.png",
               f"Broj poređenja / 1,39 n log₂ n — niz objekata iz stvarnog skupa (ključ: naziv), n = {n2}")
  plot_heatmap(rows, "brojevi", "fig3_poredjenja_brojevi.png",
               f"Broj poređenja / 1,39 n log₂ n — niz cijelih brojeva (poređenje), n = {n2}")
  plot_depth(rows)
  plot_key_cost(rows)

  print("E3: poznati seed")
  seed_rows = experiment_seed(2000 if not args.quick else 400, 200 if not args.quick else 30)
  write_csv(OUT / "seed.csv", seed_rows)
  plot_seed(seed_rows, 2000 if not args.quick else 400)
  print(f"Gotovo. Rezultati u {OUT}/")


if __name__ == "__main__":
  main()
