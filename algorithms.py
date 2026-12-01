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
