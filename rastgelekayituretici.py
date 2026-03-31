import random
isimler=["asel","yilmaz","alper","furkan","ilgin"]
soyisimler=["unlu","arslanturk","dogan","saglam","yilmaz"],
adet=int(input("kac tane isim soyisim uretilsin: "))
rastgele=[]
for i in range(adet):
    isim=random.choice(isimler)
    soyisim=random.choice(soyisimler)
    rastgele.append(f"{isim}/{soyisim}")
for a in rastgele:
    print(a)
