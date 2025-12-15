def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(4))
result = 1
a = int(input())
for i in range(a+1):
    result = result * (1+i)
print(result)