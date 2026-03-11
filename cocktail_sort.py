#!/usr/bin/env python3
"""Cocktail shaker sort — bidirectional bubble sort."""
import sys, random
def cocktail_sort(arr):
    n = len(arr); swapped = True; start = 0; end = n - 1; passes = 0
    while swapped:
        swapped = False; passes += 1
        for i in range(start, end):
            if arr[i] > arr[i+1]: arr[i], arr[i+1] = arr[i+1], arr[i]; swapped = True
        if not swapped: break
        end -= 1; swapped = False
        for i in range(end-1, start-1, -1):
            if arr[i] > arr[i+1]: arr[i], arr[i+1] = arr[i+1], arr[i]; swapped = True
        start += 1
    return passes
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    arr = random.sample(range(n*5), n)
    print(f"Input:  {arr}")
    p = cocktail_sort(arr)
    print(f"Sorted: {arr}")
    print(f"Passes: {p}")
