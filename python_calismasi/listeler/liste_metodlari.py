
sayilar = [1,23,456,5,33]
isimler = ["ahmet","canan","zeynep" , "gokhan","ali"]

print(min(sayilar)) # sayilar dizisindeki en kucuk sayıyı yazar


# ekleme
sayilar.append(12) #listenin sonuna eleman eklenir
print(sayilar)
isimler.append("cinar")
print(isimler)
sayilar.insert(0,100) # 0.indexe 100 elemanı konur diger elemnalar kayar
print(sayilar)

# silme

sayilar.pop() #son eleman silinir
sayilar.pop(0) # listenin 0. index elemanı silinir

isimler.remove("ali") # ali elemanı silinir


#siralama
sayilar.sort() #  listedeki sayı elemanlarını kucukten buyuge sıralar

