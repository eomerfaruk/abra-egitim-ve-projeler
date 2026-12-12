import time 

cumle_sayisi = 0
kelime_sayisi = 0
ort_kelime_uzunlugu = 0


metin = input(" metin gir : ")
cumle_sayisi  += 1
sozluk = {"metin": metin, " toplam  kelime sayisi:" : kelime_sayisi , "ortalama kelime uzunlugu" : ort_kelime_uzunlugu ,"cumle sayısı : ":cumle_sayisi,"en sık kullanılan kelime" : 0 }


while 1: 
    secim = int(input("secim"))
    print("1- metin analizi  \n 2- kelime arama 3- metin girme \n 4- kelime degistirme \n 5- cık ")

    if secim == 1:

        metin_liste = metin.split()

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

        sozluk = {"metin": metin, " toplam  kelime sayisi:" : kelime_sayisi , "ortalama kelime uzunlugu" : ort_kelime_uzunlugu ,"cumle sayısı : ":cumle_sayisi,"en sık kullanılan kelime" : en_sik }

        with open("raporlama.txt","a+") as file :

            file.write(sozluk)


    elif secim == 2:
        kelime = input("metinde aranacak kelimeyi girin")

        index = metin.find(kelime)
        
        while index == -1:
            
            kelime = input("dogru kelime girin")

        kac_kez_gecti = metin.count(kelime)    

    
    elif secim == 3:
        
        metin_gir = input("tekrar metin gir")
        cumle_sayisi += 1
    
    elif secim == 4:

        degisim = input("kelimegirin")
        degistirilecek_kelime = input("metindeki hangi kelşmeyle degisirilecek")
        index = metin.find(degistirilecek_kelime)
        
        while index == -1:
            degisim = input("tekrar gir.")

        metin = metin.replace(degisim , degistirilecek_kelime)
        sozluk["metin"] = metin

        with open("raporlama.txt","a+") as file :
            file.write(sozluk)


    else:
        break

