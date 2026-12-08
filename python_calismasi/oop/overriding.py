
class Animal:
    def toString(self):
        print("animal")



class Monkey(Animal):

    def toString(self): # miras alınan animal classındaki aynı isimli fonksiyon içeriği degiştirildi
        print("Monkey") # bu classta farklı bir içerik oldu bu overriding


a = Animal()
m = Monkey()

a.toString()
m.toString()
