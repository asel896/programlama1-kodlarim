def asal_mi(sayi):
    if sayi<2:
        return False
    if sayi==2:
        return True
    for i in range(2,sayi+1):
        if sayi%i==0:
            return False
        return True
print(asal_mi(2))
print(asal_mi(13))
print(asal_mi(60))

#asal ise true
#degil ise false