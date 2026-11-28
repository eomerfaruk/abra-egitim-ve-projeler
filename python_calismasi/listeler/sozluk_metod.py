

yemek_tarifi = {

    "yemekadi":"musakka",
    "yemektarifi":"tarif aciklamasi",
    "resim":"1.jpg"

}
 
sonuc = yemek_tarifi["yemekadi"]


a = yemek_tarifi.get("yemekadi") # ilgili key in valuesi değişkene atanır

b = yemek_tarifi.keys() # sozlukteki keyleri liste seklinde verir

c = yemek_tarifi.values() # sozlukteki value bilgileri liste olarak alınır

d =  yemek_tarifi.items() # sozzluk yapısı listeye cevrilir  . elemanalr listenin icinde tuple olur key value ikilileri

print(sonuc)
print(a)
print(b)
print(c)
print(d)



#guncelleme

yemek_tarifi["yemekadi"] = "manti" # ulasılan keyin valuesi değiştirildi

yemek_tarifi.update({"yemekadi":"mantı"}) # keyin valuesi değiştirildi
print(yemek_tarifi)

yemek_tarifi.pop("yemekadi") # belirtilen  key ve onun valuesi silinir



