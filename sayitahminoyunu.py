import random
deneme=0
n=random.randint(0,100)
while True:
    sayi=int(input("sayi: "))
    if sayi>n:
        print("daha kucuk sayi yaziniz")
        deneme+=1
    elif sayi<n:
        print("daha buyuk sayi yaziniz")
        deneme+=1
    else:
        deneme+=1
        print(deneme,".denemede dogru bildiniz")
        break