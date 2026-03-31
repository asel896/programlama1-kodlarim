sayi=int(input("sayi: "))
if sayi<0:
    print("negatif sayilarin faktoriyeli hesaplanmaz")
elif sayi==0 and sayi==1:
    faktoriyel=1
else:
    faktoriyel=1
    for i in range(2,sayi+1):
        faktoriyel*=i
print(faktoriyel)




def faktoriyel_hesapla(sayi):
    if sayi<0:
        print("negatif sayilarin faktoriyeli hesaplanmaz")
    elif sayi==0 and sayi==1:
        return 1
    else:
        faktoriyel=1
        for i in range(2,sayi+1):
            faktoriyel*=i
        return faktoriyel
print(faktoriyel_hesapla(5))
