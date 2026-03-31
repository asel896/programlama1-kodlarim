kelime1=input("birinci kelime:")
kelime2=input("ikinci kelime")
if len(kelime1)==len(kelime2):
    anagram=True
    for i in kelime1:
        if kelime1.count(i) != kelime2.count(i):
            anagram = False
            break
    if anagram:
        print("anagram")
    else:
        print("anagram degil")
else:
    print("anagram sayi degildir")