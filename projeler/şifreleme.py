import time

sifre = {
    'a': 'z',
    'b': 'y',
    'c': 'x',
    'd': 'w',
    'e': 'v',
    'f': 'u',
    'g': 't',
    'h': 's',
    'i': 'r',
    'j': 'q',
    'k': 'p',
    'l': 'o',
    'm': 'n',
    'n': 'm',
    'o': 'l',
    'p': 'k',
    'q': 'j',
    'r': 'i',
    's': 'h',
    't': 'g',
    'u': 'f',
    'v': 'e',
    'w': 'd',
    'x': 'c',
    'y': 'b',
    'z': 'a' ,
    ' ': ' '
}

cozme = {
    'z': 'a',
    'y': 'b',
    'x': 'c',
    'w': 'd',
    'v': 'e',
    'u': 'f',
    't': 'g',
    's': 'h',
    'r': 'i',
    'q': 'j',
    'p': 'k',
    'o': 'l',
    'n': 'm',
    'm': 'n',
    'l': 'o',
    'k': 'p',
    'j': 'q',
    'i': 'r',
    'h': 's',
    'g': 't',
    'f': 'u',
    'e': 'v',
    'd': 'w',
    'c': 'x',
    'b': 'y',
    'a': 'z',
    ' ':' '
}


metin = input("metin gir : ")

with open("metin.txt" , "w") as file :
    file.write(metin)


baslangic = time.perf_counter()
with open("metin.txt", "r" ) as file:
    
    metin_read = file.read()

sifre_kelime = ' '

for kelime in metin_read:
    kelime_uzunluk = len(kelime)
    
    for i,harf in enumerate(kelime):

        sifre_harf = sifre[harf]
        sifre_kelime = sifre_kelime + sifre_harf
        


with open("sifre.txt" , "w") as file:

    file.write(sifre_kelime)

bitis = time.perf_counter()

sifreleme_sure = bitis - baslangic

print(sifre_kelime)
print(sifreleme_sure)


cozme_baslangic = time.perf_counter()

with open("sifre.txt" , "r" ) as file :

    metin_read = file.read()


cozum_kelime = ' '
for kelime in metin_read:
    kelime_uzunluk = len(kelime)
    
    for harf in kelime:

        cozum_harf = cozme[harf]
        cozum_kelime = cozum_kelime + cozum_harf



with open("cozum.txt" , "w") as file:
    file.write(cozum_kelime)

cozum_bitis = time.perf_counter()

cozme_suresi = cozum_bitis - cozme_baslangic


with open("raporlama.txt" , "a") as file:
    file.write(metin)
    file.write(cozum_kelime)
    file.write(str(cozme_suresi))
    


