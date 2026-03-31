def armstrong_mu(sayi):
    toplam=sum(int(hane)**3 for hane in str(sayi))
    return toplam==sayi
print(armstrong_mu(153))



#1. str(sayi)
#Bu kısım, sayıyı bir string (karakter dizisi) haline çevirir. Örneğin, 153 sayısı için:
str(153)  # Çıktı: "153"
#Bu sayede, 153 sayısının basamaklarına ayrı ayrı karakterler olarak erişebiliriz: "1", "5", "3".



#2. for hane in str(sayi)
#Bu kısım, sayının her bir basamağı üzerinde döngü kurmamızı sağlar. str(sayi) bir string olduğundan, bu döngü her bir karakteri (hane) sırayla alır. Örneğin, 153 sayısı için:
#İlk adımda: hane = "1"
#İkinci adımda: hane = "5"
#Üçüncü adımda: hane = "3"


#3. int(hane)
#Bu kısım, karakter olan haneyi tekrar bir tamsayıya (integer) çevirir. Yani "1", "5", "3" karakterleri sırasıyla 1, 5, 3 tamsayılarına dönüşür.
int("1")  # Çıktı: 1
int("5")  # Çıktı: 5
int("3")  # Çıktı: 3


#4. int(hane) ** 3
#Bu kısım, tamsayıya çevrilen her hanenin küpünü alır. Örneğin:
#İlk adımda: 
1**3=1
1** 3=1
#İkinci adımda: 
5**3=125
5**3=125
#Üçüncü adımda: 
3**3=27
3**3=27



#5. sum(...)
#Bu kısım, elde edilen tüm küplerin toplamını alır. Yani:
#İlk adımda: 
1**3=1
1**3=1
#İkinci adımda: 
5**3=125
5** 3=125
#Üçüncü adımda: 
3**3=27
3** 3=27
#Bunların toplamı: 
1+125+27=153

#Genel İfade:
#Tüm ifade şu şekilde çalışır:

#str(sayi) ile sayıyı karakter dizisine çeviririz.
#Döngü ile her karakteri tek tek alırız (hane).
#Her haneyi önce int ile tamsayıya çevirip, sonra küpünü alırız.
#Son olarak bu küplerin toplamını sum() fonksiyonu ile hesaplarız.


