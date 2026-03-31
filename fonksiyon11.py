def karesi_cift_olanlar(liste):
    sonuc=[]
    for i in liste:
        if (i**2)%2==0:
            sonuc.append(i)
    return sonuc
print(karesi_cift_olanlar([1,2,9,3,5,7,4]))