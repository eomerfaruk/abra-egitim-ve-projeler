import zmq
import time
import sys 
from PyQt5.QtCore import *

from PyQt5.QtWidgets import *

context = zmq.Context()
client = context.socket(zmq.REQ) # client soketi olusturuldu
print("sunucuya baglanıyor")

client.connect("tcp://localhost:5555") #sunucuyu bu client soketi bağlanır


def window():
    app = QApplication(sys.argv)
    ekran = QDialog()

    # buton 1 düzenlemesi
    b1 = QPushButton(ekran) # buton olusturulup ekran değişkenli widgwta atandı
    b1.setText("ekleme") # buton adı baslat yaapıldı
    b1.move(20,20)# buton 20 ,20 lik kordinatlara koyuldu
    b1.clicked.connect(b1_tiklandi) # b1 butonuna tıklarsak b1_tiklandi fonksiyonuna bağlanır

    # buton 2 düzenlemesi
    b2 = QPushButton(ekran) # ekran değişken isimli widgetimize yeni bir push butonu eklendi
    b2.setText("arama")
    b2.move(100,20) #  buton widgette 40,40lık kordiantlarda konumlanır
    b2.clicked.connect(b2_tiklandi) # b2 butonuna tıklayınca b2_tiklandi fonksiyonuna bağlanır 

    b3 = QPushButton(ekran) # ekran değişken isimli widgetimize yeni bir push butonu eklendi
    b3.setText("listeleme")
    b3.move(100,20) #  buton widgette 40,40lık kordiantlarda konumlanır
    b3.clicked.connect(b3_tiklandi)

    b4 = QPushButton(ekran) # ekran değişken isimli widgetimize yeni bir push butonu eklendi
    b4.setText("odunc alma")
    b4.move(100,20) #  buton widgette 40,40lık kordiantlarda konumlanır
    b4.clicked.connect(b4_tiklandi)

    b5 = QPushButton(ekran) # ekran değişken isimli widgetimize yeni bir push butonu eklendi
    b5.setText("iade etme")
    b5.move(100,20) #  buton widgette 40,40lık kordiantlarda konumlanır
    b5.clicked.connect(b5_tiklandi)

    b6 = QPushButton(ekran) # ekran değişken isimli widgetimize yeni bir push butonu eklendi
    b6.setText("cikis")
    b6.move(100,20) #  buton widgette 40,40lık kordiantlarda konumlanır
    b6.clicked.connect(b6_tiklandi)    

    # ekran düzenlemesi
    ekran.setGeometry(600,600,600,320) # witget boyutları ve acılıs konumları ayarlandı
    ekran.setWindowTitle("kütüphane sistemi") # widget ekran baslıgı olusturuldu
    ekran.show()
    sys.exit(app.exec_())

def b1_tiklandi():
    
    ad = input("kitap adı : ")
    isbn = input("isbn gir : ")
    adet = int(input("adet gir :"))
    client.send_json({"secim":1 , "ad" : ad , "isbn" : isbn ,"adet":adet })

def b2_tiklandi():
    print("arama")
    arama = input("aranacak kitabın adı")
    client.send_json({"secim" : 2,"arama":arama})

def b3_tiklandi():
    print(" kitaplari listeleme")
    client.send_json({"secim" : 3})

def b4_tiklandi():
    print("kutuphaneden kitap alınız")
    ad = input("alinacak kitap adi")
    adet = int(input("kac adet kitap alinacak"))
    client.send_json({"secim":4 , "ad":ad , "adet":adet})

def b5_tiklandi():
    ad = input("iade edilecek kitap")
    adet = int(input("kac kitap iade edilecek"))
    
    for i in alinan_kitaplar:
        
        if ad == i["ad"]:
            if adet <= i["adet"]:
                client.send_json({"secim" : 5 , "ad":ad , "adet":adet})
                break

    print("hatali giris")

def b6_tiklandi():
    QApplication.quit()


alinan_kitaplar =[]

if __name__ == '__main__':

    window()


    while True: # mesajı kac kez aldıgı yazılacak
        print("1 : kitap ekleme /n 2: kitap arama /n 3 : listeleme /n 4: odunc alma /n 5 : iade etme")
        secim = int(input("secim yap : "))
        if secim == 1:
            b1_tiklandi()
             # istemci (client) tarafından sunucuya mesaj gönderilir

            message = client.recv_json() #sunucudan gelecek mesajı alır ve degişkene atar
            print(message)

        elif secim == 2:
            b2_tiklandi()
            message = client.recv_json() #sunucudan gelecek mesajı alır ve degişkene atar
            print(message)

        elif secim == 3:
            b3_tiklandi()
            message = client.recv_json() #sunucudan gelecek mesajı alır ve degişkene atar
            print(message)

        elif secim == 4:
            b4_tiklandi()
            message = client.recv_json()
            alinan_kitaplar.append(message)

        elif secim == 5:
            b5_tiklandi()
            message = client.recv_json()
            print(message)

        elif secim == 6:
            b6_tiklandi()
            message = client.recv_json()
            print(message)
    





