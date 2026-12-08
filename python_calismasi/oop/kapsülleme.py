
"""
kapsülleme ile dısardan bir kullanıcının class özelliklerine erişimini engelliyoruz.


"""

class BankAccount(object):

    def __init__(self , name , money , adress):

        self.__name = name   # private , degişken kapsüllendi
        self.__money = money  
        self.__adress = adress  


    def getMoney(self): # kapsüllenen degişkene metot ile ulastık
        return self.__money

    def setMoney(self ,amount ): #kapsüllenen degişkeni metoda dısardan parametre alarak degistirdik
        self.__money = amount


    def getName(self):
        return self.__name

    def setName(self , setname):
        self.__name = setname

    def getAdress(self):

        return self.__adress 

    def setAdress(self , setadress):
        self.__adress = setadress

    def __inrease(self): # metod kapsüllenerek private hale geldi , sadece class içinde kullanılır nesne bu fonksiyonu kullanamaz
        self.__money = self.__money + 300


        
    


p1 = BankAccount("omer", 123, "ev")
p2 = BankAccount("mert" , 12121 ,"paris")


# p1.inrease() # hata bu metod dısardan erişilemez
print(p1.getMoney())






