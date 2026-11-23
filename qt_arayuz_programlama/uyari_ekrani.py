
import sys

from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *



def ekran():

    app = QApplication(sys.argv)
    w = QWidget()
    w.setWindowTitle("uyari ekrani")
    w.setGeometry(0,0,300,400)

    buton1 = QPushButton(w) #buton1 değişken isimli pushbuttonumuzu w widgetimizin içine koyduk
    buton1.setText("bilgilendirme")
    buton1.move(100,50) # butonun widgetteki konumunagöre yerlestirildi

    buton1.clicked.connect(bilgilendirme)

    w.show()
    sys.exit(app.exec_())



def bilgilendirme():
    msg= QMessageBox()
    msg.setIcon(QMessageBox.information)

    msg.setText("bilgilendirme mesajıdır")
    msg.setInformativeText("bu ek bilgilendirme içeren yazidir")
    msg.setText("bilgilendirme kutusu")
    msg.setWindowTitle("bigilendirme")
    msg.setDetailedText("detaylar bunlardır")
    calis = msg.exec_()

if __name__ == '__main__':
    ekran()
