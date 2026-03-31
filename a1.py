import tkinter as tk
from tkinter import messagebox




from datetime import datetime, timedelta

class NamazVakti:
    def __init__(self, isim, vakit, hatirlatma_zamani=15):
        self.isim = isim
        self.vakit = vakit
        self.hatirlatma_zamani = vakit - timedelta(minutes=hatirlatma_zamani)

    def vakit_geldi_mi(self):
        now = datetime.now()
        return now >= self.vakit

    def hatirlatma_yap(self):
        now = datetime.now()
        if now >= self.hatirlatma_zamani and now < self.vakit:
            print(f"Hatırlatma: {self.isim} namazı {self.vakit.strftime('%H:%M')} saatinde.")

class Kullanici:
    def __init__(self, isim, konum):
        self.isim = isim
        self.konum = konum
        self.namaz_kayitlari = []

    def namaz_kildi(self, namaz_vakti):
        self.namaz_kayitlari.append((namaz_vakti.isim, datetime.now()))
        print(f"{namaz_vakti.isim} namazı kılındı ve kaydedildi.")

    def istatistikler(self):
        print(f"{self.isim} için namaz kılma istatistikleri:")
        for namaz, tarih in self.namaz_kayitlari:
            print(f"{namaz} namazı kılındı - {tarih.strftime('%d/%m/%Y %H:%M')}")

class NamazTakipSistemi:
    def __init__(self, kullanici):
        self.kullanici = kullanici
        self.namaz_vakitleri = []

    def namaz_vakitlerini_guncelle(self, vakitler):
        self.namaz_vakitleri = vakitler

    def namaz_hatirlatma(self):
        for namaz in self.namaz_vakitleri:
            namaz.hatirlatma_yap()

    def namaz_raporu(self):
        self.kullanici.istatistikler()

# Kullanıcıyı ve namaz vakitlerini oluşturma
kullanici = Kullanici("Ali", "İstanbul")

# Günlük namaz vakitlerini güncelleme
sabah = NamazVakti("Sabah", datetime(2024, 10, 12, 6, 15))
oglen = NamazVakti("Öğle", datetime(2024, 10, 12, 13, 0))
ikindi = NamazVakti("İkindi", datetime(2024, 10, 12, 16, 30))
aksam = NamazVakti("Akşam", datetime(2024, 10, 12, 19, 15))
yatsi = NamazVakti("Yatsı", datetime(2024, 10, 12, 20, 45))

namaz_takip = NamazTakipSistemi(kullanici)
namaz_takip.namaz_vakitlerini_guncelle([sabah, oglen, ikindi, aksam, yatsi])

# Namaz vakitlerinde hatırlatma yap
namaz_takip.namaz_hatirlatma()

# Kullanıcı namaz kıldığında kaydet
kullanici.namaz_kildi(sabah)

# Günlük/haftalık raporu göster
namaz_takip.namaz_raporu()
