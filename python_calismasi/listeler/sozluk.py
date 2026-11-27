

"""
sozluk => {key : value} yapısı vardır . index kavramı yoktur . keyler ile arama yapılır

"""

sehirler = ["kocaeli","istanbul"]
plakalar = [41,34]

print(plakalar[0] , sehirler[0])
print(plakalar[1] , sehirler[1])



### sozluk yapısı


plakalar_sozluk = {"kocaeli":41 , "istanbul":34}

print(plakalar_sozluk["kocaeli"]) # sozluklerin keyi alınır


plakalar_sozluk["izmir"] = 35 #  sozlukte bu key value yoksa sozluge eklendi. varsa aynı keyin value si değiştirilir 
print(plakalar_sozluk)

