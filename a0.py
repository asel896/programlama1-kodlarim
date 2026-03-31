import time
from datetime import datetime, timedelta

class SinavSayaci:
    def __init__(self, sinav_suresi):
        self.sinav_suresi = timedelta(minutes=sinav_suresi)
        self.baslangic_zamani = None

    def baslat(self):
        self.baslangic_zamani = datetime.now()
        print(f"Sınav başladı. Süre: {self.sinav_suresi.total_seconds() // 60} dakika")
    
    def kalan_zaman(self):
        if self.baslangic_zamani is None:
            return "Sınav henüz başlamadı."
        
        su_an = datetime.now()
        gecen_zaman = su_an - self.baslangic_zamani
        kalan = self.sinav_suresi - gecen_zaman

        if kalan.total_seconds() > 0:
            dakika = kalan.seconds // 60
            saniye = kalan.seconds % 60
            return f"Kalan süre: {dakika} dakika, {saniye} saniye"
        else:
            return "Süre doldu!"

    def sure_doldu_mu(self):
        if self.baslangic_zamani is None:
            return False
        
        su_an = datetime.now()
        gecen_zaman = su_an - self.baslangic_zamani
        return gecen_zaman >= self.sinav_suresi

# Örnek kullanım
sinav_sayaci = SinavSayaci(2)  # 2 dakikalık sınav
sinav_sayaci.baslat()

while not sinav_sayaci.sure_doldu_mu():
    print(sinav_sayaci.kalan_zaman())
    time.sleep(10)  # 10 saniyede bir kalan süreyi göster

print("Sınav süresi doldu!")
