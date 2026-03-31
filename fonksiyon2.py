def faktoriyel(sayi):
    if sayi<0:
        print("sayinin faktoriyeli hesaplanamaz")
    elif sayi==0 and sayi==1:
        faktoriyel=1
    else:
        faktoriyel=1
        for i in range(1,sayi+1):
            faktoriyel*=i
        return faktoriyel
print(faktoriyel(5))