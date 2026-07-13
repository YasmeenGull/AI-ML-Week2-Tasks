# performance.py

import time
from linear_search import linear_search
from binary_search import binary_search


def compare_performance(data, target):

    # Linear Search
    start = time.perf_counter()
    linear_result = linear_search(data, target)
    linear_time = time.perf_counter() - start

    # Binary Search
    start = time.perf_counter()
    binary_result = binary_search(data, target)
    binary_time = time.perf_counter() - start

    return {
        "linear_result": linear_result,
        "binary_result": binary_result,
        "linear_time": linear_time,
        "binary_time": binary_time
    }