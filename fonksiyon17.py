# panagram---alfabedeki butun harfler kullanilarak olusturulmus cumle
# string.ascii_lowercase kullanarak pangram kontrolü yapabiliriz.



# import string ifadesi, Python programında string modülünü kullanmak
# için yazılır.

#1. Sabitler (Constants):
#string.ascii_lowercase: Tüm küçük harfleri içerir ('abcdefghijklmnopqrstuvwxyz').
#string.ascii_uppercase: Tüm büyük harfleri içerir ('ABCDEFGHIJKLMNOPQRSTUVWXYZ').
#string.ascii_letters: Hem küçük hem büyük harfleri içerir ('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ').
#string.digits: Tüm rakamları içerir ('0123456789').
#string.hexdigits: Tüm onaltılık (hexadecimal) rakamları içerir ('0123456789abcdefABCDEF').
#string.punctuation: Tüm noktalama işaretlerini içerir ('!"#$%&\'()*+,-./:;<=>?@[\\]^_{|}~'`).
#string.whitespace: Boşluk karakterlerini içerir (örneğin, ' \t\n\r\x0b\x0c').


#2. Fonksiyonlar (Functions):
#string.capwords(s): Bir metindeki her kelimenin baş harfini büyütür ve kalan harfleri küçük yapar. Örneğin: "hello world" → "Hello World".

#issubset() metodu, bir kümenin başka bir kümenin elemanlarını içerip içermediğini kontrol eder ve True ya da False döner.



import string
def panagram_mi(cumle):
    alfabe=set(string.ascii_lowercase)
    return alfabe.issubset(set(cumle.lower()))   # issubset()----->alfabe kumesinin cumledeki karakter kumesinin alt kumesi olup olmadigini kontrol eder
print(panagram_mi("The quick brown fox jumps over the lazy dog"))  # True
print(panagram_mi("Hello World"))




#Cümledeki tüm karakterleri küçük harfe çevirip bir kümeye dönüştürüyoruz (set(cumle.lower())).

#Alfabenin (a'dan z'ye tüm harflerin) bu kümenin içinde olup olmadığını kontrol ediyoruz (alfabe.issubset(...)).

#Eğer tüm harfler cümlede mevcutsa True döner (pangramdır), aksi halde False döner (pangram değildir).