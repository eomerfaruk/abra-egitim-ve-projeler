
class Square(object):

    edge  = 5           
    def area(self): # self kelimesi classa ait özellikleri ve methotları , kullanabilmek içindir
                    # self objeyi ( dısarda yarattıgımız nesneyi ifade eder) 
        sonuc = 0        
        sonuc = self.edge * self.edge # self.edge ; clastaki edge degişkeini fonksiyon içinde kullanabilmek için yazıldı
        print(sonuc)                    #self.edge objemin attribute'ını  ifade eder      



s1 = Square()

print(s1)
print(s1.edge)
s1.area()


#########################################################################


class Emp(object):

    age = 25 
    salary = 1000

    def ageSalaryRatio(self): # metod ;  classın içinde tanımlanır , classsa ait behaviorlardır
        print(self.age / self.salary)



def ageSalaryRatio(age , salary): #fonksiyon : class dısında tanımlanır
    print(age / salary)


e1 = Emp()
e1.ageSalaryRatio() # Emp sınıfından üretilen nesnein metoduna ulasıldı

ageSalaryRatio(12,4444) 

#####################################################################




def findarea(pi , r):

    area = pi * r**2
    print(area)

findarea(12,4) 




