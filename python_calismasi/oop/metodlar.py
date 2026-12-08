
"""


class Person:

    def __init__(self , name , year):
        self.name = name
        self.year = year


    def intro(self): # üretilen nesneye özel method 
        print("hello there " + self.name)

    def calcAge(self):
        return 2026- self.year

p1 = Person("omer" , 1234)

p1.intro()
yas = p1.calcAge()
print(yas)
"""


class Circle:

    pi = 3.14

    def __init__(self , yaricap):
        self.yaricap = yaricap


    def cevre_hesapla(self):
        return 2 * self.pi * self.yaricap

    def alan_hesapla(self ):
        return self.pi * (self.yaricap**2)    




c1 = Circle(3)   

print(f" alan : {c1.alan_hesapla()} , cevre : {c1.cevre_hesapla()} ")