import time 

cumle_sayisi = 0
kelime_sayisi = 0
ort_kelime_uzunlugu = 0


metin = input(" metin gir : ")
cumle_sayisi  += 1
sozluk = {}


while 1: 
    
    print("1- metin analizi  \n 2- kelime arama 3- metin girme \n 4- kelime degistirme \n 5- cık ")
    secim = int(input("secim"))
    if secim == 1:
        basla = time.perf_counter()
        metin_liste = metin.split()
        kelime_uzunluk = 0
        for kelime in metin_liste:
            kelime_sayisi += 1
            kelime_uzunluk += len(kelime)
            

        ort_kelime_uzunlugu = kelime_uzunluk / kelime_sayisi

        kelimeler = metin.split()
        kelime_sayilari = {}

        for kelime in kelimeler:
            
            if kelime in kelime_sayilari:
            
                kelime_sayilari[kelime] += 1
            
            else:
                
                kelime_sayilari[kelime] = 1

        en_sik = max(kelime_sayilari, key=kelime_sayilari.get)
        bitis = time.perf_counter()

        sure = bitis - basla
        sozluk = {"metin": metin, " toplam  kelime sayisi:" : kelime_sayisi , "ortalama kelime uzunlugu" : ort_kelime_uzunlugu ,"cumle sayısı : ":cumle_sayisi,"en sık kullanılan kelime" : en_sik ,"gecen sure":sure}

        with open("raporlama.txt","a+") as file :

            file.write(str(sozluk))


    elif secim == 2:

        kelime = input("metinde aranacak kelimeyi girin")
        index = metin.find(kelime)
        
        while index == -1:
            
            kelime = input("dogru kelime girin")
        kac_kez_gecti = metin.count(kelime) 
        print(f"{kelime} kelimesi {kac_kez_gecti} kadar metinde var")   

    
    elif secim == 3:
        
        metin_gir = input("tekrar metin gir")
        cumle_sayisi += 1
    
    elif secim == 4:
        basla = time.perf_counter()
        degisim = input("kelime girin ")
        degistirilecek_kelime = input("metindeki hangi kelşmeyle degisirilecek")
        index = metin.find(degistirilecek_kelime)
        
        while index == -1:
            degisim = input("tekrar gir.")

        metin = metin.replace(degistirilecek_kelime , degisim)
        bitis = time.perf_counter()
        sure =bitis -  basla

        sozluk["metin"] = metin
        sozluk["gecen sure"] = sure
        with open("raporlama.txt","a+") as file :
            file.write(str(sozluk))
    else:
        
        break

