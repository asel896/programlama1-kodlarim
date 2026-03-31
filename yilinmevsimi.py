ay=int(input("bir tarih giriniz(1,2,...,12): "))
if ay in [12,1,2]:
    mevsim="kis"
elif ay in [3,4,5]:
    mevsim="ilkbahar"
elif ay in [6,7,8]:
    mevsim="yaz"
elif ay in [9,10,11]:
    mevsim="sonbahar"
print(f"{ay} tarihi {mevsim} mevsimindedir")

if mevsim=="gecersiz ay":
    print("gecersiz bir tarih girdiniz")



