"""

kalıtım  , daha önceden yaplmıs bir classın özelliklerini veya metotlarını kullanarak yeni bir class yaratmaktır

"""
# parent class
class Animal(object):

    def __init__(self):
        print("animal is created")


    def toString(self):
        print("animal")

    def walk(self):
        print("animal walk")
            


# child class

class Monkey(Animal): # animal classından türetilen (miras alan) bir class olusturuldu

    def __init__(self):
        super().__init__() # parent classın yapıcı metodun içerigini  child classa aktarılmasını saglıyor

        print("monkey is created")


    def toString(self):
        print("monkey")

    def climb(self):
        print("monkey  can climb")



class Bird(Animal):
    def __init__(self):
        super().__init__()
        print("bird is created")

    def fly(self):
        print("fly")


m1 = Monkey() # monkey classından nesne  üretilince animalden aldıgım miras sayesinde 
            # hem animal constructor daki print calısır hemde monkey yapıcı metodundaki print calısır


m1.toString() # monkey classından üretilen nesneini ilgili fonksiyonu calıstırıldı
m1.climb()

print("----------------------------")

b1 = Bird()

b1.fly()
b1.walk() # bird classından olusturulan nesnenin miras aldıgı classın fonksiyonunada sahip olabilir







