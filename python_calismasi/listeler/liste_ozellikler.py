


programlama_dilleri = ["python","c++","java"]

sonuc = programlama_dilleri
sonuc= type(programlama_dilleri)
sonuc = programlama_dilleri[:2]

programlama_dilleri[-1]  ="react" # son elemanın degeri değiştirilir

print(programlama_dilleri)

uzunluk = len(programlama_dilleri) # listenin eleman sayısı verilir

print(programlama_dilleri +["go","delphi"]) # listenin uzerine liste eklendi


for i in programlama_dilleri:

    print(i)



del programlama_dilleri[0] # ilk elemanı siler kalıcı sekilde
print(programlama_dilleri)   
