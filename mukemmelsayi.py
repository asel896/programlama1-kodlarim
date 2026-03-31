#Bir sayının pozitif çarpanlarının toplamı, sayının kendisine 
#eşitse mükemmel sayıdır.

sayi=int(input("sayi: "))
if sayi<=0:
    print("sayi negatif,pozitif bir sayi giriniz")
else:
    toplam=0
    for i in range(1,sayi):
        if sayi%i==0:
            toplam+=i
    if toplam==sayi:
        print(f"{sayi} mukemmel bir sayidir")
    else:
        print(f"{sayi} mukemmel bir sayi degildir")