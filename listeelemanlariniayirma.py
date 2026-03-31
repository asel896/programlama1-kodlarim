"""liste=[]
tek=0
cift=0
while True:
    sayi=input("sayi: ")
    if sayi=="a":
        break
    liste.append(int(sayi))
for i in liste:
    if i%2==0:
        cift+=1
    else:
        tek+=1
print("tek: ",tek, "cift: ",cift )

"""

def bulmaca(liste):
    tek=0
    cift=0
    for i in liste:
        if i%2==0:
            cift+=1
        else:
            tek+=1
    return tek,cift 
print(bulmaca([12,14,7,9,47,33,58]))