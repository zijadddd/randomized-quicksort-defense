
from fastapi import FastAPI, Body
from typing import List

from algorithms import randomized_quick_sort
from algorithms import quick_sort_random_lomuto
from algorithms import quick_sort_random_hoare
from algorithms import quick_sort_last_pivot
from algorithms import quick_sort_median_of_three

app = FastAPI()


@app.post("/sort/randomized")
def sort_with_randomized_quick_sort(request: List[int] = Body(...)):
  sorted_array = randomized_quick_sort(request.copy())

  return {
    "algorithm": "Randomized Quick Sort (Simple)",
    "input_size": len(request),
    "result": sorted_array
  }


@app.post("/sort/randomized/lomuto")
def sort_with_randomized_quick_sort_lomuto(request: List[int] = Body(...)):
  sorted_array = quick_sort_random_lomuto(request.copy(), 0, len(request) - 1)

  return {
    "algorithm": "Randomized Quick Sort (Lomuto)",
    "input_size": len(request),
    "result": sorted_array
  }


@app.post("/sort/randomized/hoare")
def sort_with_randomized_quick_sort_hoare(request: List[int] = Body(...)):
  sorted_array = quick_sort_random_hoare(request.copy(), 0, len(request) - 1)

  return {
    "algorithm": "Randomized Quick Sort (Hoare)",
    "input_size": len(request),
    "result": sorted_array
  }


@app.post("/sort/last")
def sort_with_quick_sort_last(request: List[int] = Body(...)):
  sorted_array = quick_sort_last_pivot(request.copy(), 0, len(request) - 1)

  return {
    "algorithm": "Quick Sort (Last Pivot)",
    "input_size": len(request),
    "result": sorted_array
  }


@app.post("/sort/median-of-3")
def sort_with_quick_sort_median_of_3(request: List[int] = Body(...)):
  sorted_array = quick_sort_median_of_three(request.copy(), 0, len(request) - 1)

  return {
    "algorithm": "Quick Sort (Median of Three)",
    "input_size": len(request),
    "result": sorted_array
  }
