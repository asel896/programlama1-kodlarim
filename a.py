class Cihaz:
    def __init__(self, isim):
        self.isim = isim
        self.durum = False  # Cihaz başlangıçta kapalıdır

    def ac(self):
        self.durum = True
        print(f"{self.isim} açıldı.")

    def kapat(self):
        self.durum = False
        print(f"{self.isim} kapatıldı.")

    def durum_goster(self):
        return "Açık" if self.durum else "Kapalı"


class Aydinlatma(Cihaz):
    def __init__(self, isim, reng):
        super().__init__(isim)
        self.reng = reng

    def renk_degistir(self, yeni_renk):
        self.reng = yeni_renk
        print(f"{self.isim} rengini {yeni_renk} olarak değiştirdi.")


class Isitma(Cihaz):
    def __init__(self, isim):
        super().__init__(isim)
        self.sicaklik = 20  # Başlangıç sıcaklığı

    def sicaklik_degistir(self, yeni_sicaklik):
        self.sicaklik = yeni_sicaklik
        print(f"{self.isim} sıcaklığı {yeni_sicaklik}°C olarak ayarlandı.")


class Oda:
    def __init__(self, isim):
        self.isim = isim
        self.cihazlar = []

    def cihaz_ekle(self, cihaz):
        self.cihazlar.append(cihaz)

    def durum_goster(self):
        print(f"{self.isim} odasındaki cihazlar:")
        for cihaz in self.cihazlar:
            print(f"- {cihaz.isim}: {cihaz.durum_goster()}")


class Ev:
    def __init__(self, adres):
        self.adres = adres
        self.odalar = []

    def oda_ekle(self, oda):
        self.odalar.append(oda)

    def durum_goster(self):
        print(f"{self.adres} adresindeki evdeki odalar:")
        for oda in self.odalar:
            oda.durum_goster()




# Ev oluşturma
ev = Ev("1234 Akıllı Cadde")

# Oda oluşturma
oturma_odu = Oda("Oturma Odası")
yatak_odasi = Oda("Yatak Odası")

# Cihazlar oluşturma
lamba = Aydinlatma("Oturma Lambası", "Beyaz")
isitma = Isitma("Yatak Oda Isıtması")

# Cihazları odalara ekleme
oturma_odu.cihaz_ekle(lamba)
yatak_odasi.cihaz_ekle(isitma)

# Odaları eve ekleme
ev.oda_ekle(oturma_odu)
ev.oda_ekle(yatak_odasi)

# Test
lamba.ac()
isitma.sicaklik_degistir(25)

# Durumları gösterme
ev.durum_goster()
