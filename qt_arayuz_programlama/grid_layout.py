import sys 
from PyQt5.QtCore import *

from PyQt5.QtWidgets import *



class App(QDialog):
    def __init__(self):
        super().__init__()
        self.baslik = "PyQt5 dersi"
        self.sol = 0
        self.ust = 0
        self.en = 300
        self.boy = 400
        self.initGUI()

    def initGUI(self):

        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol , self.ust , self.en , self.boy)

        self.GridOlustur()
        self.YatayDuzen()

        # olusturulan kutu arayuzleri pencerede ne sekilde hizalanacagı belirlenir
        ekranArayuz = QVBoxLayout() # kutu arayuzu olusturuldu widget'ları dikey olarak (yukarıdan aşağıya) sıralamak için kullanılan bir yerleşim düzenidir (Layout).
        ekranArayuz.addWidget(self.gridkumesi)
        ekranArayuz.addWidget(self.yatayduzen)
        self.setLayout(ekranArayuz)
        self.show()

    def GridOlustur(self):
        self.gridkumesi =  QGroupBox("Grid kutular") # widget'ları başlıklı bir grup kutusu içerisinde toplamak için kullanılır.
        arayuz = QGridLayout() # grid arayuzu olusturuldu. widget'ları satır ve sütunlardan oluşan bir ızgara (tablo) düzeninde yerleştirmek için kullanılır. 

        arayuz.addWidget(QPushButton("1") , 0,0) # grid arayuzune buton eklendi
        arayuz.addWidget(QPushButton("2") , 0,1)
        arayuz.addWidget(QPushButton("3") , 0,2)
        arayuz.addWidget(QPushButton("4") , 1,0)
        arayuz.addWidget(QPushButton("5") , 1,1)
        arayuz.addWidget(QPushButton("6") , 1,2)
        arayuz.addWidget(QPushButton("7") , 2,0)
        arayuz.addWidget(QPushButton("8") , 2,1)
        arayuz.addWidget(QPushButton("9") , 2,2)
        arayuz.addWidget(QPushButton("0") , 3,1)    

        self.gridkumesi.setLayout(arayuz)  # 10 butonlu grid yapısını gridkumesi QGroubBox kutusunun içine bağlıyoruz  
        
    def YatayDuzen(self):
        self.yatayduzen = QGroupBox("Yata Duzen") # kutu arayüzü olusturuldu .  grup kutusu olusturulur

        #widget'ları yatay olarak, yani soldan sağa doğru sıralamak için kullanılan bir Layout sınıfıdır.
        arayuz2 = QHBoxLayout() # yatay duzen  eklendi.İçerisine widget yerleştirmek için bir Layout kullanman gerekir.

        butonmavi = QPushButton("mavi",self) # buton olusturuldu
        butonmavi.clicked.connect(self.tikla_mavi) # butona tıklayınca fonksiypna yönlendiriliyor
        arayuz2.addWidget(butonmavi) # buton yeni olusturulan arayuz duzenine eklenir
       
        
        butonkirmizi = QPushButton("kirmizi", self)
        butonkirmizi.clicked.connect(self.tikla_kirmizi)
        arayuz2.addWidget(butonkirmizi)
       
       
        self.yatayduzen.setLayout(arayuz2)  

    
    
    
    def tikla_mavi(self):
        print("tiklandi")


    def tikla_kirmizi(self):
        print("kirmizi")

if __name__ == '__main__':

    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())

