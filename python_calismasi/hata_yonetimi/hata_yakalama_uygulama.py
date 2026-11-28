

liste  = [ "1","3","5","20a","34c","abc","60"]


for x in liste:
    try: # listedeki olası sayısala cevrilemeyen degerler  için hatalar yakalanır
        sonuc = int(x) # burda hata cıkarsa  except'e gidilir
        print(x)

    except ValueError: #yakalanan hatalar atlanır 
        continue

####################################################


while True:
    sayi = input("sayi : ")

    if(sayi == "q"):
        break

    try:
        sonuc = float(sayi) #input olarak aldıgımız değer sayısal olmuyorsa hata yakalar ve except bloguna gider
        print(f"girilen sayi {sonuc}")
        break # değişkendeki değer sayısala cevriliyosa döngüden cıkılır
    except ValueError: # yakalanan hat için mesaj yazılır
        print("gecersiz sayi ")
        continue



###################################################

urun = {"urunadi":"samsung" , "fiyat":10000}

def get (liste , key):

    try:
        return liste[key]
    except KeyError: # sozluk key hatası yakalar ve bu bloga gelir
        return None  


sonuc =  get(urun , "fiyat")
print(sonuc)





