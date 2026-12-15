"""Generatori ulaznih nizova za stress_test.py.

Normalni nizovi (slucajan, skoro sortiran) daju osnovnu liniju, a napadacki
(sortiran, isti brojevi, McIlroy, poznati seed) su napravljeni da obore
odredjene varijante QuickSorta.
"""
from __future__ import annotations

import random
import sys
import threading
from typing import Callable

from algorithms import SortMetrics, quick_sort_median_of_three, quick_sort_fixed_seed
from records import COLLATIONS, distinct_usernames, make_real_records, make_records, real_keys


def random_array(n: int, rng: random.Random) -> list[int]:
  return [rng.randint(0, 1_000_000) for _ in range(n)]


def sorted_array(n: int, rng: random.Random) -> list[int]:
  return list(range(n))


def reversed_array(n: int, rng: random.Random) -> list[int]:
  return list(range(n, 0, -1))


def equal_array(n: int, rng: random.Random) -> list[int]:
  return [7] * n


def organ_pipe_array(n: int, rng: random.Random) -> list[int]:
  # 0, 1, ..., n/2, ..., 1, 0
  half = n // 2
  return list(range(half)) + list(range(n - half - 1, -1, -1))


def nearly_sorted_array(n: int, rng: random.Random) -> list[int]:
  # Sortiran niz u kojem je 1% parova zamijenjeno (npr. vremenske oznake u logu).
  array = list(range(n))
  for _ in range(max(1, n // 100)):
    i, j = rng.randrange(n), rng.randrange(n)
    array[i], array[j] = array[j], array[i]
  return array


# McIlroy, "A killer adversary for Quicksort" (1999).
# Elementi na pocetku nemaju vrijednost ("gas"). Kad algoritam uporedi dva
# takva elementa, jedan dobija konacnu vrijednost ("solid"), i to tako da
# izabrani pivot bude sto losiji. Kad sortiranje zavrsi, imamo ulaz za koji
# isti deterministicki algoritam radi najvise posla.
class _Adversary:
  def __init__(self, n: int) -> None:
    self.values: list[int | None] = [None] * n
    self.solid = 0
    self.candidate: int | None = None
    self.gas_value = n  # gas je uvijek veci od svakog solid elementa

  def _freeze(self, index: int) -> None:
    self.values[index] = self.solid
    self.solid += 1

  def compare(self, x: int, y: int) -> int:
    if self.values[x] is None and self.values[y] is None:
      self._freeze(x if x == self.candidate else y)
    if self.values[x] is None:
      self.candidate = x
    elif self.values[y] is None:
      self.candidate = y
    vx = self.values[x] if self.values[x] is not None else self.gas_value
    vy = self.values[y] if self.values[y] is not None else self.gas_value
    return vx - vy


class _GasItem:
  # Element koji algoritam sortira umjesto broja; svako poredjenje ide kroz adversary.
  __slots__ = ("index", "adversary")

  def __init__(self, index: int, adversary: _Adversary) -> None:
    self.index = index
    self.adversary = adversary

  def __lt__(self, other: "_GasItem") -> bool:
    return self.adversary.compare(self.index, other.index) < 0

  def __le__(self, other: "_GasItem") -> bool:
    return self.adversary.compare(self.index, other.index) <= 0

  def __gt__(self, other: "_GasItem") -> bool:
    return self.adversary.compare(self.index, other.index) > 0

  def __ge__(self, other: "_GasItem") -> bool:
    return self.adversary.compare(self.index, other.index) >= 0


def _run_with_deep_recursion(function: Callable[[], None]) -> None:
  # Napadacki ulaz pravi rekurziju dubine ~n, pa lokalno dizemo limit i stek.
  old_limit = sys.getrecursionlimit()
  old_stack = threading.stack_size()
  errors: list[BaseException] = []

  def target() -> None:
    try:
      function()
    except BaseException as exc:
      errors.append(exc)

  try:
    sys.setrecursionlimit(100_000)
    threading.stack_size(128 * 1024 * 1024)
    thread = threading.Thread(target=target)
    thread.start()
    thread.join()
  finally:
    threading.stack_size(old_stack)
    sys.setrecursionlimit(old_limit)
  if errors:
    raise errors[0]


def mcilroy_killer(sort_function: Callable, n: int) -> list[int]:
  """Pravi napadacki ulaz za dati deterministicki QuickSort.

  Napadac poznaje kod servera (repo je javan), pa algoritam pokrece lokalno.
  Radi za svaku varijantu koja ne koristi pravu slucajnost, ukljucujuci i
  slucajni pivot s poznatim seedom.
  """
  adversary = _Adversary(n)
  items = [_GasItem(i, adversary) for i in range(n)]
  _run_with_deep_recursion(lambda: sort_function(items, 0, n - 1, SortMetrics()))
  # Elementi koje algoritam nikad nije morao razlikovati dobijaju preostale vrijednosti.
  for i in range(n):
    if adversary.values[i] is None:
      adversary._freeze(i)
  return [value for value in adversary.values]


def mcilroy_median_of_three(n: int, rng: random.Random) -> list[int]:
  return mcilroy_killer(quick_sort_median_of_three, n)


def known_seed_attack(n: int, rng: random.Random) -> list[int]:
  return mcilroy_killer(quick_sort_fixed_seed, n)


# Redoslijed je i redoslijed u izvjestaju. "attack" oznacava napadacke nizove.
GENERATORS: dict[str, tuple[Callable[[int, random.Random], list[int]], bool]] = {
  "random": (random_array, False),
  "nearly-sorted": (nearly_sorted_array, False),
  "sorted": (sorted_array, True),
  "reversed": (reversed_array, True),
  "equal": (equal_array, True),
  "organ-pipe": (organ_pipe_array, True),
  "mcilroy-median3": (mcilroy_median_of_three, True),
  "known-seed": (known_seed_attack, True),
}


# ---------------------------------------------------------------- nizovi objekata
#
# Svaki brojni generator iznad se pretvara u niz objekata s tekstualnim
# kljucem: i-ta najmanja vrijednost dobija i-ti najmanji naziv iz stvarnog skupa
# (data/realni_skup.csv; tekst, cifre i znakovi). Relativni poredak i jednakosti
# ostaju isti, pa je napadacki niz brojeva i dalje napadacki kad se pretvori u
# objekte (algoritam vidi isti redoslijed poredjenja).

def _keys(source: str, n: int, rng: random.Random) -> list[str]:
  # source = "real" (stvarni nazivi iz data/realni_skup.csv) ili "synthetic" (generisana korisnicka imena)
  return real_keys(n, rng) if source == "real" else distinct_usernames(n, rng)


def _records(source: str, keys: list[str], rng: random.Random) -> list[dict]:
  return make_real_records(keys) if source == "real" else make_records(keys, rng)


def _as_records(generator: Callable[[int, random.Random], list[int]], collation: str = "unicode",
                source: str = "real") -> Callable[[int, random.Random], list[dict]]:
  def make(n: int, rng: random.Random) -> list[dict]:
    values = generator(n, rng)
    distinct = sorted(set(values))
    key_rng = random.Random(rng.random())
    pool = sorted(_keys(source, len(distinct), key_rng), key=COLLATIONS[collation])
    key_of = {v: pool[i] for i, v in enumerate(distinct)}
    return _records(source, [key_of[v] for v in values], key_rng)
  return make


def _few_unique(source: str) -> Callable[[int, random.Random], list[dict]]:
  # Mnogo duplikata: samo 15 razlicitih kljuceva (kao sortiranje po kategoriji ili gradu).
  def make(n: int, rng: random.Random) -> list[dict]:
    pool = _keys(source, 15, rng)
    return _records(source, [rng.choice(pool) for _ in range(n)], rng)
  return make


def object_generators(collation: str = "unicode",
                      source: str = "real") -> dict[str, tuple[Callable[[int, random.Random], list[dict]], bool]]:
  """Generatori nizova objekata za dati poredak kljuca i izvor kljuceva.

  Napadacki niz mora biti napravljen za poredak koji server koristi: niz koji je
  sortiran po Unicode poretku nije sortiran po bosanskoj abecedi (i obrnuto).
  source = "real": stvarni nazivi (dataset.py); "synthetic": generisana korisnicka imena.
  """
  generators = {name: (_as_records(generator, collation, source), attack)
                for name, (generator, attack) in GENERATORS.items()}
  generators["few-unique"] = (_few_unique(source), True)
  return generators


OBJECT_GENERATORS = object_generators("unicode")
