arr = [4,5,4,3,2,3,1]

unique = set()
result=[]

for i in arr:
    if i not in unique:
        unique.add(i)
        result.append(i)
print(result)
