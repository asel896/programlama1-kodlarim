def asal_mi(sayi):
    if sayi<2:
        return False
    if sayi==2:
        return True
    for i in range(2,sayi+1):
        if sayi%i==0:
            return False
        return True
    
def asal_sayilari_bul(sayi1,sayi2):
    asal_sayilar=[]
    for sayi in range(sayi1,sayi2+1):
        if asal_mi(sayi):
            asal_sayilar.append(sayi)
    return asal_sayilar

sayi1=int(input("İlk sayıyı girin: "))
sayi2=int(input("İkinci sayıyı girin: "))

print(f"{sayi1} ile {sayi2} arasındaki asal sayılar: {asal_sayilari_bul}")




