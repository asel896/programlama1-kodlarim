metin=input("metin: ")
kelimeler=metin.split(" ")
kelimesayilari={}
for kelime in kelimeler:
    kelime=kelime.lower()
    if kelime in kelimesayilari:
        kelimesayilari[kelime]+=1
    else:
        kelimesayilari[kelime]=1
print(kelimesayilari)



