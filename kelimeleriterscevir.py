def kelimeleriterscevir(cumle):
    kelimeler=cumle.split(" ")
    ters_kelimeler=[]
    for kelime in kelimeler:
        ters_kelimeler.append(kelime[::-1])
        terscumle=" ".join(ters_kelimeler)
    return terscumle
print(kelimeleriterscevir("asel selam"))

