a=int(input("enter number:"))
result=[]
for i in range(1, a * 2, 2):
    result.append(i)
print(*result, sep=",")