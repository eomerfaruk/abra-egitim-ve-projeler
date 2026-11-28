
ogrenciler = {
    101:{
        "ad": "yigit",
        "soyad":"bilgi",
        "dogumyili":2011,
        "notlar":(40,80,90)
    },
    102:{
        "ad": "mert",
        "soyad":"bilgi",
        "dogumyili":2011,
        "notlar":(80,80,80)
    },
    103:{
        "ad": "ali",
        "soyad":"bilgi",
        "dogumyili":2011,
        "notlar":(40,70,70)
    }
}


ogrenci_no = int(input("ogrenci no:"))
ogrenci = ogrenciler[ogrenci_no]
ortlama = (ogrenci["notlar"][0] + ogrenci["notlar"][1] + ogrenci["notlar"][2])/3 # sozlukte ogrenci bilgisi olan notlar keysinden 3 değeri alıp ortalama bulunur

print(type(ogrenci))
print(ogrenci)
print(ortlama)
