import random
sayi=random.randint(0,100)
print("***bir sayi tahmin ediniz***")
deneme=0
while True:
    tahmin=int(input("tahmininiz: "))
    if tahmin==sayi:
        break
    elif tahmin!=sayi:
        if tahmin<sayi:
            deneme+=1
            print("daha buyuk bir sayi giriniz")
        elif tahmin>sayi:
            deneme+=1
            print("daha kucuk bir sayi giriniz")
print(f"Tebrikler! {deneme} denemede doğru tahmin ettiniz.")