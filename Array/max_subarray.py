def max_subarray_sum(arr, k):
    # Edge case
    if len(arr) < k:
        return None

    # Initial window sum
    window_sum = sum(arr[:k])
    max_sum = window_sum

    # Slide the window
    for i in range(k, len(arr)):
        window_sum += arr[i]      # add next element
        window_sum -= arr[i - k]  # remove element going out
        max_sum = max(max_sum, window_sum)

    return max_sum


arr = [2, 1, 5, 1, 3, 2]
k = 3
print(max_subarray_sum(arr, k))
