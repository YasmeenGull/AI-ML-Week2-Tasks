# main.py

from performance import compare_performance


def main():

    numbers = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]

    print("========== Search Algorithms ==========")
    print("Dataset:", numbers)

    target = int(input("\nEnter number to search: "))

    result = compare_performance(numbers, target)

    print("\n========== Results ==========")

    if result["linear_result"] != -1:
        print(f"Linear Search: Found at index {result['linear_result']}")
    else:
        print("Linear Search: Element not found")

    if result["binary_result"] != -1:
        print(f"Binary Search: Found at index {result['binary_result']}")
    else:
        print("Binary Search: Element not found")

    print("\n========== Performance ==========")

    print(f"Linear Search Time : {result['linear_time']:.10f} seconds")
    print(f"Binary Search Time : {result['binary_time']:.10f} seconds")

    if result["linear_time"] < result["binary_time"]:
        print("\nLinear Search was faster.")
    elif result["binary_time"] < result["linear_time"]:
        print("\nBinary Search was faster.")
    else:
        print("\nBoth algorithms took approximately the same time.")


if __name__ == "__main__":
    main()