kelime=input("kelime: ")
kelimeyeni=kelime[::-1]
print(kelimeyeni)



kelime=input("kelime: ")
yenikelime=""
for i in kelime:
    yenikelime=i+yenikelime
print(yenikelime)





kelime=input("kelime: ")
yenikelime=""
for i in kelime:
    yenikelime+=i
print(yenikelime[::-1])

