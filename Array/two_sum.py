# Hash map
def twoSum(arr, target):
    seen = {}

    for i, num in enumerate(arr):
        need = target - num

        if need in seen:
            return [seen[need], i]

        seen[num] = i
    
print(twoSum([3, 4, 5, 6, 8], 11))


def twoSum(arr,target):
    nums = [(num,i) for i,num in enumerate(arr)]
    nums.sort()
    
    left = 0
    right = len(nums)-1
    
    while left < right:
        total=nums[left][0] + nums[right][0]
        if total==target:
            return [nums[left][1],nums[right][1]]
        elif total < target:
            left+=1
        else:
            right-=1
print(twoSum([3,4,5,6,8],11))



# If array is sorted, we can use this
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
