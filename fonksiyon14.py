def fibonacci_ilk_n(n):
    fib=[0,1]
    for i in range(n-2):
        yeni=fib[-1]+fib[-2]
        fib.append(yeni)
    return fib
print(fibonacci_ilk_n(10))