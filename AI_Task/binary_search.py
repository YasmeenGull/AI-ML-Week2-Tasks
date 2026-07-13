# binary_search.py

def binary_search(data, target):
    """
    Searches for the target element using Binary Search.
    Returns the index if found, otherwise returns -1.
    """

    left = 0
    right = len(data) - 1

    while left <= right:

        middle = (left + right) // 2

        if data[middle] == target:
            return middle

        elif data[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    return -1