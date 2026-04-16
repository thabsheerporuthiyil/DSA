arr = [3,5,7,9,13]
target = 14

left = 0
right = len(arr) - 1

while left < right:
    s = arr[left] + arr[right]

    if s == target:
        print(left, right)
        break

    elif s < target:
        left += 1
    else:
        right -= 1
