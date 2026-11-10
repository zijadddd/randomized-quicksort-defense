from fastapi import FastAPI, Body
from typing import List

from algorithms import randomized_quick_sort

app = FastAPI()

@app.post("/sort/randomized")
def sort_with_randomized_quick_sort(request: List[int] = Body(...)): 
  sorted_array = randomized_quick_sort(request)

  return {
    "algorithm": "Randomized Quick Sort (Secure)", 
    "input_size": len(request),
    "result": sorted_array
  }