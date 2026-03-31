import random
n=random.randint(0,100)
print(n)
while True:
    sayi=int(input("sayi: "))
    if sayi<n:
        print("daha buyuk bir sayi giriniz")
    elif sayi>n:
        print("daha kucuk bir sayi giriniz")
    else:
        print(f"sayi {sayi} bildiniz")