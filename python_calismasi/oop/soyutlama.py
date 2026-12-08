from abc import ABC , abstractmethod # classları veya fonksiyonları soyutlamak için kullanıcagımız kutuphane


class Animal(ABC): # ABC ile animal classı soyutlandı artık bu classtan nesne üretilemez

                        
    @abstractmethod     # class fonksiyonu soyutladı
    def walk(self):     # En az 1 tane abstractmethod şarttır
        pass

    @abstractmethod
    def run(self):
        pass


class Bird(Animal):
    # Eğer Bird sınıfı walk ve run metotlarını override etmezse
    # Bird sınıfından da nesne üretilemez!
    
    def __init__(self):
        super().__init__()
        print("bird")

    def walk(self): # soyut classtaki soyut walk fonksiyonu bu calssta soyut olmaz
        print("Kuş yürüyor")

    def run(self):
        print("Kuş koşuyor")

# a = Animal() animal classı soyutlandıgı için nesne üretilemez
b  = Bird() 
b.walk()
b.run()

print(b)


class Hayvan(ABC):
    def __init__(self, name, age):
        # Tüm hayvanlarda ortak olan alanlar soyut sınıfta tanımlanır
        self.name = name
        self.age = age

    @abstractmethod
    def make_sound(self):
        pass


class Dog(Hayvan):
    def __init__(self, name, age, breed):
        # Üst sınıfın constructor'ını çağırarak name ve age özelliklerini yükleriz
        super().__init__(name, age)
        self.breed = breed  # Köpeğe özel ek özellik

    def make_sound(self):
        print("Hav hav!")



# h = Hayvan() hayvan classından nesne üretilemez    
 
d = Dog("aas" , 12,2323)
d.make_sound()
     