

class Calc(object):
    # init metodu
    def __init__(self , a , b):    
        # attribute
        self.value1 = a
        self.value2 = b

    def add(self): # topama metodu
        return self.value1 + self.value2

    def multiply(self): # carpma metodu 
        return self.value1 * self.value2

     

c1 = Calc(12,4)

print(c1.add())








