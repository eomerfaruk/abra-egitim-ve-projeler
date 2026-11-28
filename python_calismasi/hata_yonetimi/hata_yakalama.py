

"""
hata yönetimi try-except ile saglanır program derlenirken kırılmamasını devam etmesini sağlar

"""

try: #try blogu bu bloktaki kodların olası hatalarını yakalamaya calısır

    x = int(input(" x : "))
    y = int(input(" y : "))
except: # # yakalnanan hatalar için haa mesajı üretir 
    print("giris hatasi")


try: 
    a = int(input(" a : "))
    b = int(input(" b : "))
    print(a / b)
except ZeroDivisionError: # sadece sıfıra bölme hatası yakalar ve mesajı verir
    print("sifira bölme hatasi")    

except ValueError: #sadece  değişkene deger verme hatası olan durumları yakalar ve hata mesajı döner.
    print("degisken sayı olmalıdır")

except Exception as e: # exception hatası genel hata yakalama durumu . 
    print(e)