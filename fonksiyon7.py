def en_buyuk_sayi(liste):
    return max(liste)
print(en_buyuk_sayi([22,45,68,99999,777]))




def en_buyuk_sayi(liste):
    en_buyuk=liste[0]
    for i in range(len(liste)):
        if liste[i]>en_buyuk:
            en_buyuk=liste[i]
    return en_buyuk
print(en_buyuk_sayi([5,66666,777,6564,5689]))