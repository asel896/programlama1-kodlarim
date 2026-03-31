sayi=int(input("sayi: "))
fib=[0,1]
for i in range(sayi):
    yeni=fib[-1]+fib[-2]
    fib.append(yeni)
print(fib)


sayi=int(input("sayi: "))
a,b=0,1
for i in range(sayi):
    print(a)
    a,b=b,a+b