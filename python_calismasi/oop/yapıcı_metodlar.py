
class Animal(object):

    def __init__(self, name , age): # constructor (yapıcı) metodu , özellikleri dısardan parametre alarak deger atanır
                                    # farklı özellikte aynı sınıftan nesne türetebiliriz
        self.name = name
        self.age = age
        

    def getAge(self): # self objeye nesneye ulasmasını sağlıyor nesneye ait oldugunu belirtiriz
        return self.age 


    def getName(self):
        print(self.name)




a1 = Animal("dog" , 12)
a2 = Animal("cat" , 4)
a3= Animal("bird", 6)

a2.getName()
 





