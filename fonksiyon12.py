def kume_kesismesi(liste1, liste2):
    return list(set(liste1) & set(liste2))
print(kume_kesismesi([7,9,11,256,897],[7,11,897,639,777]))

#set(liste) listeyi kumeye cevirir
#& kesisim operatoru