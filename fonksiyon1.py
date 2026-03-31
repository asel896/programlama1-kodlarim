def fibonacci(n):
    fib=[0,1]
    while len(fib)<n:
        yeni=fib[-1]+fib[-2]
        fib.append(yeni)
    return fib
print(fibonacci(10))
