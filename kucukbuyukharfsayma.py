metin=input("metin: ")
kucukharfsayisi=0
buyukharfsayisi=0
for i in metin:
    if i.lower()==i:
        kucukharfsayisi+=1
    elif i.upper()==i:
        buyukharfsayisi+=1
print(kucukharfsayisi)
print(buyukharfsayisi)