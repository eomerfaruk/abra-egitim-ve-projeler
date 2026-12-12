
import json
import time


# 2- JSON dosyasındaki verileri oku
with open("kume.json", "r", encoding="utf-8") as file:
    veriler = json.load(file)

# 3- Listeleri kümeye dönüştür
A = set(veriler["liste1"])
B = set(veriler["liste2"])

# 4- Küme işlemlerini gerçekleştir ve sürelerini ölç

# Birleşim
baslangic = time.perf_counter()# o anki sureyi alıyor
birlesim = A.union(B)
bitis = time.perf_counter()
birlesim_suresi = bitis - baslangic 

# Kesişim
baslangic = time.perf_counter()
kesisim = A.intersection(B)
bitis = time.perf_counter()
kesisim_suresi = bitis - baslangic

# A - B farkı
baslangic = time.perf_counter()
fark_AB = A.difference(B)
bitis = time.perf_counter()
fark_AB_suresi = bitis - baslangic

# B - A farkı
baslangic = time.perf_counter()
fark_BA = B.difference(A)
bitis = time.perf_counter()
fark_BA_suresi = bitis - baslangic

# 5- Sonuçları sözlük içerisinde sakla
sonuclar = {
    "birlesim": {
        "sonuc": sorted(birlesim),
        "sure": birlesim_suresi
    },
    "kesisim": {
        "sonuc": sorted(kesisim),
        "sure": kesisim_suresi
    },
    "A-B": {
        "sonuc": sorted(fark_AB),
        "sure": fark_AB_suresi
    },
    "B-A": {
        "sonuc": sorted(fark_BA),
        "sure": fark_BA_suresi
    }
}

# 6- Sonuçları başka bir JSON dosyasına yaz
with open("sonuclar.json", "w", encoding="utf-8") as file:
    json.dump(sonuclar, file, ensure_ascii=False, indent=4)

print("Küme işlemleri tamamlandı!")
print("Sonuçlar sonuclar.json dosyasına kaydedildi.")
