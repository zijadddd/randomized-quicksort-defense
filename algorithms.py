import random

def randomized_quick_sort(array: list[int]) -> list[int]:
  if (len(array) <= 1):
    return array

  pivot_index = random.randint(0, len(array) - 1)
  pivot = array[pivot_index]

  array_without_pivot = array[:pivot_index] + array[pivot_index+1:]

  left_side = [x for x in array_without_pivot if x <= pivot]
  right_side = [x for x in array_without_pivot if x > pivot]

  sorted_array = randomized_quick_sort(left_side) + [pivot] + randomized_quick_sort(right_side)

  return sorted_array