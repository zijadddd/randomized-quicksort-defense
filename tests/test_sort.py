"""Testovi ispravnosti: svaki algoritam mora dati isti poredak kao ugradjeni sorted().

Pokretanje:  python -m pytest -q
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from algorithms import (  # noqa: E402
  SortMetrics, heap_sort, introsort, merge_sort, quick_sort_fixed_seed, quick_sort_last_pivot,
  quick_sort_median_of_three, quick_sort_random_hoare, quick_sort_random_lomuto,
  quick_sort_three_way, randomized_quick_sort, timsort_builtin,
)
from inputs import GENERATORS, OBJECT_GENERATORS, _run_with_deep_recursion, object_generators  # noqa: E402
from records import KLJUC, bs_kljuc, reference_sort, unwrap, wrap  # noqa: E402

IN_PLACE = {
  "lomuto": quick_sort_random_lomuto, "hoare": quick_sort_random_hoare,
  "last": quick_sort_last_pivot, "median": quick_sort_median_of_three,
  "fixed-seed": quick_sort_fixed_seed, "three-way": quick_sort_three_way,
  "introsort": introsort, "timsort": timsort_builtin, "merge": merge_sort, "heap": heap_sort,
}
ALL = ["randomized", *IN_PLACE]


def run(name: str, array: list) -> list:
  array = list(array)
  if name == "randomized":
    return randomized_quick_sort(array, SortMetrics())
  return IN_PLACE[name](array, 0, len(array) - 1, SortMetrics())


def run_deep(name: str, array: list) -> list:
  # Neki napadacki ulazi prave rekurziju dubine ~n.
  out: list = []
  _run_with_deep_recursion(lambda: out.extend(run(name, array)))
  return out


@pytest.mark.parametrize("name", ALL)
@pytest.mark.parametrize("n", [0, 1, 2, 3, 10, 257])
def test_random_integers(name, n):
  rng = random.Random(n)
  for _ in range(20):
    array = [rng.randint(-50, 50) for _ in range(n)]
    assert run(name, array) == sorted(array)


@pytest.mark.parametrize("name", ALL)
def test_strings_with_diacritics_and_symbols(name):
  words = ["Žena", "zebra", "čaj", "ćevapi", "džep", "đak", "abc", "ABC", "a-1", "a_1", "#tag",
           "123", "9", "šuma", "ljubav", "njiva", "Zz", "", " razmak", "émile", "ćevapi"]
  rng = random.Random(1)
  for _ in range(30):
    rng.shuffle(words)
    assert run(name, words) == sorted(words)


@pytest.mark.parametrize("name", ALL)
@pytest.mark.parametrize("collation", ["unicode", "bs"])
@pytest.mark.parametrize("input_name", list(OBJECT_GENERATORS))
def test_objects_all_inputs(name, collation, input_name):
  generator, _ = object_generators(collation)[input_name]
  records = generator(300, random.Random(7))
  items = wrap(records, KLJUC, collation)
  result = unwrap(run_deep(name, items))
  assert [r[KLJUC] for r in result] == reference_sort(records, KLJUC, collation)
  # nijedan objekat nije izgubljen ni dupliran
  assert sorted(r["id"] for r in result) == list(range(len(records)))


@pytest.mark.parametrize("input_name", list(GENERATORS))
def test_object_inputs_keep_order_of_number_inputs(input_name):
  # Isti seed: niz objekata mora imati isti relativni poredak kao niz brojeva.
  numbers = GENERATORS[input_name][0](200, random.Random(3))
  records = OBJECT_GENERATORS[input_name][0](200, random.Random(3))
  keys = [r[KLJUC] for r in records]
  for i in range(len(numbers) - 1):
    a, b = numbers[i], numbers[i + 1]
    x, y = keys[i], keys[i + 1]
    assert (a < b) == (x < y) and (a == b) == (x == y)


def test_bosnian_alphabet():
  rijeci = ["žaba", "zec", "šešir", "sat", "njiva", "nos", "ljiljan", "lav", "đak", "džep", "dan",
            "ćup", "čaša", "cvijet", "beba", "auto"]
  assert sorted(rijeci, key=bs_kljuc) == [
    "auto", "beba", "cvijet", "čaša", "ćup", "dan", "džep", "đak", "lav", "ljiljan",
    "nos", "njiva", "sat", "šešir", "zec", "žaba"]
  # velika i mala slova po abecedi su ista; cifre prije slova
  assert sorted(["b", "A", "a", "1"], key=bs_kljuc) == ["1", "A", "a", "b"]
  # Unicode poredak je drugaciji: 'č' je iza 'z', a veliko slovo prije malog
  assert sorted(["čaj", "zec", "Auto"]) == ["Auto", "zec", "čaj"]


@pytest.mark.parametrize("collation", ["unicode", "bs"])
def test_sorted_input_is_sorted_in_its_collation(collation):
  # "sortiran" niz objekata mora biti sortiran u poretku za koji je napravljen
  records = object_generators(collation)["sorted"][0](300, random.Random(5))
  keys = [r[KLJUC] for r in records]
  assert keys == reference_sort(records, KLJUC, collation)


def test_real_dataset():
  # stvarni skup: vise od 9000 razlicitih naziva, mijesaju se tekst, cifre i znakovi
  from dataset import load
  names = [r["naziv"] for r in load()]
  assert len(names) == len(set(names)) > 9000
  assert any(c.isdigit() for n in names for c in n)
  assert any(not c.isalnum() for n in names for c in n)
  records = object_generators("unicode", "real")["random"][0](500, random.Random(1))
  assert all(r[KLJUC] in set(names) for r in records)
