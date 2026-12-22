"""Stvarni skup podataka za testiranje: nazivi iz stvarnog sistema (mijesaju se tekst, cifre i znakovi).

Skup je spremljen u data/realni_skup.csv (ide u repozitorij), pa svi clanovi tima
rade s istim podacima. Ova skripta ga je napravila jednom, iz javno dostupnih
izvora koji postoje na macOS/Unix sistemima:

  rijec      engleske rijeci iz rjecnika (/usr/share/dict/words, Webster's 2nd)
  ime        licna imena (/usr/share/dict/propernames)
  program    nazivi programa i stranica uputstava (/usr/bin, /usr/share/man/man1),
             npr. "c++filt", "crc325.34", "4ccconv.1", "@TSET@.1"
  lokal      nazivi lokalizacija (/usr/share/locale), npr. "af_ZA.ISO8859-1"
  framework  nazivi sistemskih biblioteka (/System/Library/Frameworks)

Pokretanje (samo ako treba ponovo napraviti CSV):  python dataset.py
"""
from __future__ import annotations

import csv
import os
import random
from functools import lru_cache
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent / "data" / "realni_skup.csv"
MAX_KEY_LENGTH = 100
WORDS_SAMPLE = 6000   # rjecnik ima 235.976 rijeci; uzima se slucajan uzorak


def _lines(path: str) -> list[str]:
  with open(path, encoding="utf-8", errors="ignore") as f:
    return [line.strip() for line in f if line.strip()]


def _names(directory: str) -> list[str]:
  try:
    return sorted(os.listdir(directory))
  except OSError:
    return []


def build(seed: int = 2026) -> list[dict]:
  rng = random.Random(seed)
  rows: list[tuple[str, str]] = []
  words = _lines("/usr/share/dict/words")
  rows += [(w, "rijec") for w in rng.sample(words, min(WORDS_SAMPLE, len(words)))]
  rows += [(n, "ime") for n in _lines("/usr/share/dict/propernames")]
  rows += [(n, "program") for n in _names("/usr/bin")]
  rows += [(n, "program") for n in _names("/usr/share/man/man1")]
  rows += [(n, "lokal") for n in _names("/usr/share/locale")]
  rows += [(n.replace(".framework", ""), "framework") for n in _names("/System/Library/Frameworks")]
  seen: set[str] = set()
  out = []
  for name, category in rows:
    if name and len(name) <= MAX_KEY_LENGTH and name not in seen and not name.startswith("."):
      seen.add(name)
      out.append({"naziv": name, "kategorija": category})
  rng.shuffle(out)
  return out


def save(rows: list[dict]) -> None:
  CSV_PATH.parent.mkdir(exist_ok=True)
  with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["naziv", "kategorija"])
    writer.writeheader()
    writer.writerows(rows)


@lru_cache(maxsize=1)
def load() -> list[dict]:
  """Ucitava skup iz CSV-a: lista {"naziv": ..., "kategorija": ...}."""
  with open(CSV_PATH, encoding="utf-8", newline="") as f:
    return list(csv.DictReader(f))


if __name__ == "__main__":
  data = build()
  save(data)
  counts: dict[str, int] = {}
  for r in data:
    counts[r["kategorija"]] = counts.get(r["kategorija"], 0) + 1
  print(f"{len(data)} naziva -> {CSV_PATH}")
  for k, v in sorted(counts.items(), key=lambda kv: -kv[1]):
    print(f"  {k:10} {v}")
