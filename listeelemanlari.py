liste=[11,23,59,47,8887,777]
enbuyuk=max(liste)
enkucuk=(min(liste))
print("enbuyuk:" ,enbuyuk,"enkucuk:" ,enkucuk)


liste=[11,23,59,47,8887,777]
enbuyuk=liste[0]
for i in range(len(liste)):
    if liste[i]>enbuyuk:
        enbuyuk=liste[i]
enkucuk=liste[0]
for i in range(len(liste)):
    if liste[i]<enkucuk:
        enkucuk=liste[i]
print("enbuyuk:" ,enbuyuk,"enkucuk:" ,enkucuk)
