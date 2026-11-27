

markalar = ["toyota","bmw","renault","mercedes"]

liste_eleman_sayisi = len(markalar)

print(liste_eleman_sayisi)


ilk_eleman = markalar[0] # listenin ilk elemanı
son_eleman = markalar[-1] # listenin son elemanı


markalar[2] = "togg" # 3. eleman güncellendi
print(markalar)

elemanmi = "togg" in markalar # listenin içinde togg varmı . true false döndürür
print(elemanmi)


markalar_slicing  = markalar[:2] #2. indexe kadarki elemanları alır 2. indexi almaz



