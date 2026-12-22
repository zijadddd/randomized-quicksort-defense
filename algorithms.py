from __future__ import annotations

import random
from dataclasses import dataclass, asdict


@dataclass
class SortMetrics:
  comparisons: int = 0
  swaps: int = 0
  partitions: int = 0
  max_recursion_depth: int = 0

  def enter(self, depth: int) -> None:
    self.max_recursion_depth = max(self.max_recursion_depth, depth)

  def to_dict(self) -> dict:
    return asdict(self)


def _swap(array: list[int], i: int, j: int, metrics: SortMetrics) -> None:
  if i != j:
    array[i], array[j] = array[j], array[i]
    metrics.swaps += 1


# QS-Random (jednostavna verzija; kreira nove liste, nema zamjene elemenata)
def randomized_quick_sort(
  array: list[int], metrics: SortMetrics | None = None, depth: int = 1
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  metrics.enter(depth)

  if len(array) <= 1:
    return array

  metrics.partitions += 1
  pivot_index = random.randint(0, len(array) - 1)
  pivot = array[pivot_index]
  array_without_pivot = array[:pivot_index] + array[pivot_index + 1:]

  left_side, right_side = [], []
  for x in array_without_pivot:
    metrics.comparisons += 1
    if x <= pivot:
      left_side.append(x)
    else:
      right_side.append(x)

  return (
    randomized_quick_sort(left_side, metrics, depth + 1)
    + [pivot]
    + randomized_quick_sort(right_side, metrics, depth + 1)
  )


# QS-Random (Lomuto)
def quick_sort_random_lomuto(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  metrics.enter(depth)

  if low < high:
    metrics.partitions += 1
    pivot_index = random.randint(low, high)
    _swap(array, pivot_index, high, metrics)

    pivot = array[high]
    i = low - 1
    for j in range(low, high):
      metrics.comparisons += 1
      if array[j] <= pivot:
        i += 1
        _swap(array, i, j, metrics)

    _swap(array, i + 1, high, metrics)
    pivot_index = i + 1
    quick_sort_random_lomuto(array, low, pivot_index - 1, metrics, depth + 1)
    quick_sort_random_lomuto(array, pivot_index + 1, high, metrics, depth + 1)

  return array


# QS-Random (Hoare)
def quick_sort_random_hoare(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  metrics.enter(depth)

  if low < high:
    metrics.partitions += 1
    pivot_index = random.randint(low, high)
    # Kod Hoare particioniranja pivot postavljamo na low kako bi
    # razdvajanje uvijek napredovalo i uz nepovoljan izbor pivota.
    _swap(array, pivot_index, low, metrics)
    pivot = array[low]
    i, j = low - 1, high + 1

    while True:
      while True:
        i += 1
        metrics.comparisons += 1
        if not (array[i] < pivot):
          break

      while True:
        j -= 1
        metrics.comparisons += 1
        if not (array[j] > pivot):
          break

      if i >= j:
        pivot_index = j
        break

      _swap(array, i, j, metrics)

    quick_sort_random_hoare(array, low, pivot_index, metrics, depth + 1)
    quick_sort_random_hoare(array, pivot_index + 1, high, metrics, depth + 1)

  return array


# QS-last (pivot zadnji)
def quick_sort_last_pivot(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  metrics.enter(depth)

  if low < high:
    metrics.partitions += 1
    pivot = array[high]
    i = low - 1
    for j in range(low, high):
      metrics.comparisons += 1
      if array[j] <= pivot:
        i += 1
        _swap(array, i, j, metrics)

    _swap(array, i + 1, high, metrics)
    pivot_index = i + 1
    quick_sort_last_pivot(array, low, pivot_index - 1, metrics, depth + 1)
    quick_sort_last_pivot(array, pivot_index + 1, high, metrics, depth + 1)

  return array


def _median_of_three_index(array: list[int], low: int, mid: int, high: int,
             metrics: SortMetrics) -> int:
  # Brojimo i poredjenja utrosena na izbor medijane.
  a, b, c = array[low], array[mid], array[high]
  metrics.comparisons += 1
  if a < b:
    metrics.comparisons += 1
    if b < c:
      return mid
    metrics.comparisons += 1
    return high if a < c else low
  metrics.comparisons += 1
  if a < c:
    return low
  metrics.comparisons += 1
  return high if b < c else mid


# QS-Median-of-3
def quick_sort_median_of_three(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  metrics.enter(depth)

  if low < high:
    metrics.partitions += 1
    mid = (low + high) // 2
    pivot_index = _median_of_three_index(array, low, mid, high, metrics)
    _swap(array, pivot_index, high, metrics)

    pivot = array[high]
    i = low - 1
    for j in range(low, high):
      metrics.comparisons += 1
      if array[j] <= pivot:
        i += 1
        _swap(array, i, j, metrics)

    _swap(array, i + 1, high, metrics)
    pivot_index = i + 1
    quick_sort_median_of_three(array, low, pivot_index - 1, metrics, depth + 1)
    quick_sort_median_of_three(array, pivot_index + 1, high, metrics, depth + 1)

  return array


FIXED_SEED = 42


def _lomuto_partition(array: list[int], low: int, high: int,
                      metrics: SortMetrics) -> int:
  # Pivot mora vec biti na poziciji high.
  pivot = array[high]
  i = low - 1
  for j in range(low, high):
    metrics.comparisons += 1
    if array[j] <= pivot:
      i += 1
      _swap(array, i, j, metrics)
  _swap(array, i + 1, high, metrics)
  return i + 1


# QS-Random sa fiksnim seedom (namjerno predvidiv izbor pivota)
def quick_sort_fixed_seed(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1,
  rng: random.Random | None = None
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  # Svaki poziv izvana krece od istog seeda, pa je redoslijed pivota uvijek isti.
  rng = rng if rng is not None else random.Random(FIXED_SEED)
  metrics.enter(depth)

  if low < high:
    metrics.partitions += 1
    _swap(array, rng.randint(low, high), high, metrics)
    pivot_index = _lomuto_partition(array, low, high, metrics)
    quick_sort_fixed_seed(array, low, pivot_index - 1, metrics, depth + 1, rng)
    quick_sort_fixed_seed(array, pivot_index + 1, high, metrics, depth + 1, rng)

  return array


# QS-Random s trostrukom podjelom (Dijkstra 3-way partition)
def quick_sort_three_way(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  metrics.enter(depth)

  if low < high:
    metrics.partitions += 1
    _swap(array, random.randint(low, high), low, metrics)
    pivot = array[low]
    # array[low..lt-1] < pivot, array[lt..i-1] == pivot, array[gt+1..high] > pivot
    lt, i, gt = low, low + 1, high
    while i <= gt:
      metrics.comparisons += 1
      if array[i] < pivot:
        _swap(array, lt, i, metrics)
        lt += 1
        i += 1
      else:
        metrics.comparisons += 1
        if array[i] > pivot:
          _swap(array, i, gt, metrics)
          gt -= 1
        else:
          i += 1

    # Elementi jednaki pivotu (lt..gt) su na svom mjestu i ne idu u rekurziju.
    quick_sort_three_way(array, low, lt - 1, metrics, depth + 1)
    quick_sort_three_way(array, gt + 1, high, metrics, depth + 1)

  return array


def _sift_down(array: list[int], low: int, root: int, end: int,
               metrics: SortMetrics) -> None:
  # Hrpa (max-heap) zauzima array[low..end]; djeca od root su na 2k+1 i 2k+2 relativno od low.
  while True:
    child = low + 2 * (root - low) + 1
    if child > end:
      return
    if child + 1 <= end:
      metrics.comparisons += 1
      if array[child] < array[child + 1]:
        child += 1
    metrics.comparisons += 1
    if array[root] < array[child]:
      _swap(array, root, child, metrics)
      root = child
    else:
      return


def _heap_sort_range(array: list[int], low: int, high: int,
                     metrics: SortMetrics) -> None:
  size = high - low + 1
  for start in range(low + size // 2 - 1, low - 1, -1):
    _sift_down(array, low, start, high, metrics)
  for end in range(high, low, -1):
    _swap(array, low, end, metrics)
    _sift_down(array, low, low, end - 1, metrics)


# Introsort (Musser 1997): QuickSort, a kad dubina predje 2*log2(n), HeapSort
def introsort(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1,
  depth_limit: int | None = None
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  if depth_limit is None:
    size = high - low + 1
    depth_limit = 2 * max(size, 1).bit_length() - 2  # 2 * floor(log2(n))
  metrics.enter(depth)

  if low < high:
    if depth > depth_limit:
      _heap_sort_range(array, low, high, metrics)
      return array

    metrics.partitions += 1
    mid = (low + high) // 2
    _swap(array, _median_of_three_index(array, low, mid, high, metrics), high, metrics)
    pivot_index = _lomuto_partition(array, low, high, metrics)
    introsort(array, low, pivot_index - 1, metrics, depth + 1, depth_limit)
    introsort(array, pivot_index + 1, high, metrics, depth + 1, depth_limit)

  return array


class _CountingInt:
  # Omotac oko broja koji broji svako poredjenje koje napravi sorted().
  # sorted() koristi samo operator <, pa je dovoljno brojati __lt__.
  __slots__ = ("value", "metrics")

  def __init__(self, value: int, metrics: SortMetrics) -> None:
    self.value = value
    self.metrics = metrics

  def __lt__(self, other: "_CountingInt") -> bool:
    self.metrics.comparisons += 1
    return self.value < other.value


# Referentni: ugradjeni sorted() (Timsort)
def timsort_builtin(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  wrapped = sorted(_CountingInt(x, metrics) for x in array[low:high + 1])
  array[low:high + 1] = [w.value for w in wrapped]
  return array


def _merge(array: list[int], low: int, mid: int, high: int,
           metrics: SortMetrics) -> None:
  left = array[low:mid + 1]
  right = array[mid + 1:high + 1]
  i = j = 0
  k = low
  while i < len(left) and j < len(right):
    metrics.comparisons += 1
    if left[i] <= right[j]:
      array[k] = left[i]
      i += 1
    else:
      array[k] = right[j]
      j += 1
    k += 1
  # Najvise jedna od dvije liste ima preostale elemente.
  array[k:high + 1] = left[i:] + right[j:]


# Referentni: MergeSort (top-down, dodatna memorija O(n))
def merge_sort(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  metrics.enter(depth)

  if low < high:
    mid = (low + high) // 2
    merge_sort(array, low, mid, metrics, depth + 1)
    merge_sort(array, mid + 1, high, metrics, depth + 1)
    _merge(array, low, mid, high, metrics)

  return array


# Referentni: HeapSort (bez rekurzije, uvijek O(n log n))
def heap_sort(
  array: list[int], low: int, high: int,
  metrics: SortMetrics | None = None, depth: int = 1
) -> list[int]:
  metrics = metrics if metrics is not None else SortMetrics()
  if low < high:
    _heap_sort_range(array, low, high, metrics)
  return array
