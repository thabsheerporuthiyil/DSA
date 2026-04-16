arr = [3,4,5,7,1]

prefix = [0]*len(arr)
prefix[0] = arr[0]

for i in range(1,len(arr)):
    prefix[i] = prefix[i-1] + arr[i]
print(prefix)

l=1
r=3

s = prefix[r]-prefix[l-1]
print(s)
