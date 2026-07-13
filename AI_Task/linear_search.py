# linear_search.py

def linear_search(data, target):
    """
    Searches for the target element using Linear Search.
    Returns the index if found, otherwise returns -1.
    """

    for index in range(len(data)):
        if data[index] == target:
            return index

    return -1