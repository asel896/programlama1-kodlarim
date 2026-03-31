liste=input("liste olusturun: ").split(",")  #split(',') metodu ile girilen metin parçalanarak bir liste haline getirilir.
yeni_liste=[]
for i in liste:
    yeni_liste.append(int(i)*2)
print(yeni_liste)