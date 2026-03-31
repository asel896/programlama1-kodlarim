sayi=int(input("sayi: "))
sayac=0
if sayi>=2:
    for i in range(2,sayi):
        if sayi%i==0:
            sayac+=1
    if sayac==0:
        print("asaldir")
    else:
        print("asal degildir")
else:
    print("asal degildir.")