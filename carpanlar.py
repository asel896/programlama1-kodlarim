liste=[]
sayi=int(input("sayi: "))
if sayi>0:
    for i in range(1,sayi+1):
        if sayi%i==0:
            liste.append(i)
elif sayi<0:
    for i in range(-(sayi-1),0,-1):
        if sayi%i==0:
            liste.append(-i)
    for i in range(1,-sayi+1):
        if sayi%i==0:
            liste.append(i)
else:
    print("sifir girmeyiniz")
print(liste)
