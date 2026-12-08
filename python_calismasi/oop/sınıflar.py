

class Person: # sınıf olusturuldu
    
    # class değişkenleri


# constructor (yapıcı metod) # olusturulan her nesne için burası mutlaka calısır . self : obje uzerine bir değer aktarılacagı zaman self kullanılır , ve selfın uzerine hangi ozellikler eklencekse self ten sonra eklenır
    def __init__(self , name , year): # tanımlanacak olan objeler zerine eklenecek değişkenler
        #obje değişkenleri
        self.name = name
        self.year = year
        print("init metodu calıstı")

p1 = Person("omer" , 1234) # Person classı üzerinden p1 nesnesi yaratıldı

print(p1)