liste=[]
while True:
    sayi=(input("sayi: "))
    if sayi=="q":
        break
    liste.append(int(sayi))
    print(liste)
   
ort=sum(liste)/len(liste)
print(ort)