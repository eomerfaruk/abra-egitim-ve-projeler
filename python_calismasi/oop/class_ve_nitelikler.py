

class Employee: # employe adında class olusturuldu
    pass

class Animal() :
    # attirbute = age , adress , name vb.
    #behavior (davranıs)  = fonksiyonlar , işlevler
   
    pass



employe = Employee() # Employee sınıfından bir nesne yaratıldı



class Footblaller: # özellikleri belli olan class sınıfı
    age = 30
    name = "omer"
    footbal_club = "barselona"

f1 = Footblaller() # Footballer nesnesi  olusuturuldu  olusturulan nesnein özellikleri
                    # class ta belirlendi . nesne olusturuldugunda özellikler önceden yazılmısıtr
print(f1.age)
print(f1.name)


f1.footbal_club = "real_madrid"
print(f1.footbal_club) #real_madrid olarak degiştirildi