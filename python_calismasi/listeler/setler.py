




meyveler = {"elma" , "armut" , "kiraz"} # küme oluşturuldu 
meyveler2 = {"elma","armut" , "kiraz" , "kavun"}

meyveler.add("karpuz") # kumeye eklendi kumelerde index yok hangi indexe eklendi bilemeyiz 
kume = meyveler.update(meyveler2) # iki kume toplanır aynı olanlar ikinci defa

meyveler.remove("elma") # kumedeki elma elemanını siler

print(kume)
print(meyveler)







