def cift_sayilari_bul(liste):
    cift_sayilar=[]
    for i in liste:
      if i%2==0:
            cift_sayilar.append(i)   
    return cift_sayilar
   
print(cift_sayilari_bul([2,6,8,47,33,96,111]))

            



