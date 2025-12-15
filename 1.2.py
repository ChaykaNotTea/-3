def Fibbonachy(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return Fibbonachy(n-1) + Fibbonachy(n-2)
print(Fibbonachy(4))

def Fib_through_iter(n):
    if n <= 1:
        return n
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr
print(Fib_through_iter(4))