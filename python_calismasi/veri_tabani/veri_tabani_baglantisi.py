
import sqlite3 

connection = sqlite3.connect("deneme.db")
print("veri tabani baglantısı hazır")


cursor = connection.cursor() #  baglanan veri tabani nesnesi olusturuldu

# execute veti tabanı ıcın sorgu yapılabilir
cursor.execute("Select * from customers") # veritabanındaki customers tablosunun butun kolonları alınır 