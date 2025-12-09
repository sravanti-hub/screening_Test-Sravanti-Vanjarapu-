n= int(input("Enter a number: "))

# if even -> use a-1 count, else use a count
length = n if n % 2 != 0 else n - 1

result = []
for i in range(1, length + length, 2):
    result.append(i)

print(*result, sep=", ")
