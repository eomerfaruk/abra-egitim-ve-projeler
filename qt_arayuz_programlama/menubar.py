


import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

class App(QWidget):

    def __init__(self):
        super().__init__()

        self.baslik = "MenuBar"
        self.sol = 0
        self.ust = 0
        self.boy = 300
        self.en = 300
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol , self.ust , self.en , self.boy)

        self.Sayigirdisi()
        self.tercihgirdisi()
        self.textgirdisi()
        self.show()
        
    def Sayigirdisi(self):

        sayi , okbasildi = QInputDialog.getInt(self, "bir sayi giriniz : " , "sayi : ", 20 , 0 ,100)
        if okbasildi :
            print(sayi)

    def tercihgirdisi(self):
        
        icerik = ("mavi" , "kirmizi" ,"sari")
        tercih , okbasildi = QInputDialog.getItem(self , "get item fonksiyonu" ,"rengini sec :" ,icerik , 0 ,False)

        if okbasildi:
            print(tercih)

    def textgirdisi(self):

        yazi  , okbasildi  = QInputDialog.getText(self , "text girme","ad gir : " , QLineEdit.Normal ," isim ")
        if okbasildi:
            print("hosgeldiniz" , + yazi)
        

if __name__ == '__main__':

    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())




