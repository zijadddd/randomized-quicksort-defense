import random

# QS-Random (jednostavna verzija)
def randomized_quick_sort(array: list[int]) -> list[int]:
  if len(array) <= 1:
    return array

  pivot_index = random.randint(0, len(array) - 1)
  pivot = array[pivot_index]

  array_without_pivot = array[:pivot_index] + array[pivot_index + 1:]

  left_side = [x for x in array_without_pivot if x <= pivot]
  right_side = [x for x in array_without_pivot if x > pivot]

  sorted_array = (
    randomized_quick_sort(left_side)
    + [pivot]
    + randomized_quick_sort(right_side)
  )

  return sorted_array

# QS-Random (Lomuto)
def quick_sort_random_lomuto(array: list[int], low: int, high: int):
  if low < high:
    pivot_index = random.randint(low, high)
    array[pivot_index], array[high] = array[high], array[pivot_index]

    pivot = array[high]
    i = low - 1

    for j in range(low, high):
      if array[j] <= pivot:
        i += 1
        array[i], array[j] = array[j], array[i]

    array[i + 1], array[high] = array[high], array[i + 1]
    pivot_index = i + 1

    quick_sort_random_lomuto(array, low, pivot_index - 1)
    quick_sort_random_lomuto(array, pivot_index + 1, high)

  return array

# QS-Random (Hoare)
def quick_sort_random_hoare(array: list[int], low: int, high: int):
  if low < high:
    pivot_index = random.randint(low, high)
    pivot = array[pivot_index]

    i = low - 1
    j = high + 1

    while True:
      i += 1
      while array[i] < pivot:
        i += 1

      j -= 1
      while array[j] > pivot:
        j -= 1

      if i >= j:
        pivot_index = j
        break

      array[i], array[j] = array[j], array[i]

    quick_sort_random_hoare(array, low, pivot_index)
    quick_sort_random_hoare(array, pivot_index + 1, high)

  return array

# QS-last (pivot zadnji)
def quick_sort_last_pivot(array: list[int], low: int, high: int):
  if low < high:
    pivot = array[high]
    i = low - 1

    for j in range(low, high):
      if array[j] <= pivot:
        i += 1
        array[i], array[j] = array[j], array[i]

    array[i + 1], array[high] = array[high], array[i + 1]
    pivot_index = i + 1

    quick_sort_last_pivot(array, low, pivot_index - 1)
    quick_sort_last_pivot(array, pivot_index + 1, high)

  return array

# QS-Median-of-3
def quick_sort_median_of_three(array: list[int], low: int, high: int):
  if low < high:
    mid = (low + high) // 2

    candidates = [
      (array[low], low),
      (array[mid], mid),
      (array[high], high)
    ]

    candidates.sort(key=lambda x: x[0])
    pivot_index = candidates[1][1]

    array[pivot_index], array[high] = array[high], array[pivot_index]

    pivot = array[high]
    i = low - 1

    for j in range(low, high):
      if array[j] <= pivot:
        i += 1
        array[i], array[j] = array[j], array[i]

    array[i + 1], array[high] = array[high], array[i + 1]
    pivot_index = i + 1

    quick_sort_median_of_three(array, low, pivot_index - 1)
    quick_sort_median_of_three(array, pivot_index + 1, high)

  return array
