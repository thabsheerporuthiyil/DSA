def bubble_sort(arr):
    n = len(arr)
    for pass_num in range(n - 1):
        swapped = False                        # track if any swap happened

        for j in range(n - 1 - pass_num):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:                        # no swaps = already sorted!
            break

    return arr


# Already sorted — exits after 1 pass!
print(bubble_sort([1, 2, 5, 4, 3]))
