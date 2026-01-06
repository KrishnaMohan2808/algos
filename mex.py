import sys
import heapq

def solve_sliding_window_mex():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n, k = int(input_data[0]), int(input_data[1])
    arr = list(map(int, input_data[2:]))

    # Frequency map for elements in the current window
    freq = {}
    
    # Min-heap to track missing non-negative integers
    # We only need to track numbers from 0 up to k
    missing = []
    in_missing_set = [True] * (k + 1)
    for i in range(k + 1):
        heapq.heappush(missing, i)

    def add_to_window(val):
        freq[val] = freq.get(val, 0) + 1
        # If this was a missing candidate, it's no longer missing
        if val <= k:
            in_missing_set[val] = False

    def remove_from_window(val):
        freq[val] -= 1
        if freq[val] == 0:
            del freq[val]
            # If a candidate in range [0, k] is gone, add it back to missing
            if val <= k:
                in_missing_set[val] = True
                heapq.heappush(missing, val)

    results = []

    # 1. Initialize the first window
    for i in range(k):
        add_to_window(arr[i])

    # Helper to get the current smallest missing value
    def get_mex():
        while missing and not in_missing_set[missing[0]]:
            heapq.heappop(missing)
        return missing[0]

    results.append(get_mex())

    # 2. Slide the window
    for i in range(k, n):
        remove_from_window(arr[i - k])
        add_to_window(arr[i])
        results.append(get_mex())

    print(*(results))

if __name__ == "__main__":
    solve_sliding_window_mex()