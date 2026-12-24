import zmq
import sys 
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *

context = zmq.Context()
client = context.socket(zmq.REQ) # client soketi olusturuldu
print("sunucuya baglanıyor")

client.connect("tcp://localhost:5555") #sunucuyu bu client soketi bağlanır


def window():
    global ekran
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
    b2.move(120,20) #  buton widgette 40,40lık kordiantlarda konumlanır
    b2.clicked.connect(b2_tiklandi) # b2 butonuna tıklayınca b2_tiklandi fonksiyonuna bağlanır 

    b3 = QPushButton(ekran) # ekran değişken isimli widgetimize yeni bir push butonu eklendi
    b3.setText("listeleme")
    b3.move(220,20) #  buton widgette 40,40lık kordiantlarda konumlanır
    b3.clicked.connect(b3_tiklandi)

    b4 = QPushButton(ekran) # ekran değişken isimli widgetimize yeni bir push butonu eklendi
    b4.setText("odunc alma")
    b4.move(20,70) #  buton widgette 40,40lık kordiantlarda konumlanır
    b4.clicked.connect(b4_tiklandi)

    b5 = QPushButton(ekran) # ekran değişken isimli widgetimize yeni bir push butonu eklendi
    b5.setText("iade etme")
    b5.move(120,70) #  buton widgette 40,40lık kordiantlarda konumlanır
    b5.clicked.connect(b5_tiklandi)

    b6 = QPushButton(ekran) # ekran değişken isimli widgetimize yeni bir push butonu eklendi
    b6.setText("cikis")
    b6.move(220,70) #  buton widgette 40,40lık kordiantlarda konumlanır
    b6.clicked.connect(b6_tiklandi)    

    # ekran düzenlemesi
    ekran.setGeometry(600,600,600,320) # witget boyutları ve acılıs konumları ayarlandı
    ekran.setWindowTitle("kütüphane sistemi") # widget ekran baslıgı olusturuldu
    ekran.show()
    return app.exec_()

    
def b1_tiklandi():
    
    ad, ok = QInputDialog.getText(ekran, "Kitap Ekleme", "Kitap adı:")
    if not ok:
        return

    isbn, ok = QInputDialog.getText(ekran, "Kitap Ekleme", "ISBN:")
    if not ok:
        return

    adet, ok = QInputDialog.getInt(ekran, "Kitap Ekleme", "Kitap adedi:", 1, 1, 100000)

    if not ok:
        return

    client.send_json({
        "secim": 1,
        "ad": ad,
        "isbn": isbn,
        "adet": adet
    })

    message = client.recv_json()
    QMessageBox.information(ekran, "Sunucu Yanıtı", str(message))

def b2_tiklandi():
    
    arama, ok = QInputDialog.getText(ekran, "Kitap Arama", "Aranacak kitabın adı:")

    if not ok:
        return

    client.send_json({
        "secim": 2,
        "arama": arama
    })

    message = client.recv_json()

    QMessageBox.information(ekran, "Kitap Arama Sonucu", str(message))


def b3_tiklandi():
    
    client.send_json({"secim": 3})

    message = client.recv_json()

    sonuc = ""

    for kitap in message:

        sonuc += f"Kitap adı: {kitap['ad']}\n"
        sonuc += f"ISBN: {kitap['isbn']}\n"
        sonuc += f"Adet: {kitap['adet']}\n"
        sonuc += "------------------\n"

    QMessageBox.information(ekran, "Kitap Listesi", sonuc if sonuc else "Kitap bulunamadı.")

def b4_tiklandi():
    
    ad, ok = QInputDialog.getText(ekran, "Ödünç Alma", "Alınacak kitabın adı:")

    if not ok:
        return

    adet, ok = QInputDialog.getInt(ekran, "Ödünç Alma", "Kaç adet alınacak:", 1, 1, 100000)

    if not ok:
        return

    client.send_json({
        "secim": 4,
        "ad": ad,
        "adet": adet
    })

    message = client.recv_json()

    if "ad" in message:

        bulundu = False

        for kitap in alinan_kitaplar:

            if kitap["ad"].lower() == ad.lower():
                kitap["adet"] += adet
                bulundu = True
                break

        if not bulundu:
            alinan_kitaplar.append({
                "ad": ad,
                "adet": adet
            })

    QMessageBox.information(ekran, "Ödünç Alma Sonucu", str(message))

    if "ad" in message:

        alinan_kitaplar.append({
            "ad": ad,
            "adet": adet
        })

def b5_tiklandi():
    
    ad, ok = QInputDialog.getText(ekran, "Kitap İade", "İade edilecek kitabın adı:")

    if not ok:
        return

    adet, ok = QInputDialog.getInt(ekran, "Kitap İade", "Kaç adet iade edilecek:", 1, 1, 100000)

    if not ok:
        return

    iskitap = False

    for i in alinan_kitaplar:

        if ad.lower() == i["ad"].lower():

            iskitap = True

            if adet <= i["adet"]:

                client.send_json({
                    "secim": 5,
                    "ad": ad,
                    "adet": adet
                })

                message = client.recv_json()

                if message.get("durum") == "iade basarili":

                    i["adet"] -= adet

                    if i["adet"] == 0:
                        alinan_kitaplar.remove(i)

                QMessageBox.information(ekran, "İade Sonucu", str(message))

            else:
                QMessageBox.warning(ekran, "Hata", "İade edilecek adet fazla!")

            break

    if not iskitap:
        QMessageBox.warning(ekran, "Hata", "Bu kitap ödünç aldığınız kitaplar arasında bulunmuyor.")



def b6_tiklandi():
    
    client.send_json({"secim": 6})

    message = client.recv_json()

    QMessageBox.information(ekran, "Çıkış", str(message))

    QApplication.quit()


alinan_kitaplar =[]

if __name__ == '__main__':

    sys.exit(window())




