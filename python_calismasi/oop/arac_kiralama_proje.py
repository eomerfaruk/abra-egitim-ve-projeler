import datetime

class VehicleRent(object): # arac kiralama classsı 

    def __init__ (self , stock ):
        self.stock = stock
        self.now = 0

    def displayStock(self): # stokta bulunan arac sayısı
        print("{} vehicle available to rent".format(self.stock))
        return self.stock

    def rentHourly(self , n ): # saatlik araba kiralama
        # n : musateri tarafından kiralanmak istenen arac sayısı
       
        if( n <= 0):
            print("number should be positive")
            return None
      
        elif n > self.stock:
            print("suan elimizde {} kadar arac bulunamıyor".format(self.stock))

            return None
        else:
            self.now = datetime.datetime.now() # kiralamanın gerceklstigi zamanaı kaydederiz
            print(" rented a {}  vehicle for hourly at {} hours".format( n , self.now.hour))
            self.stock -= n #stoktaki araba sayısını kiralanmak istenen araba sayısından cıkarılıyor
            return self.now

    def rentDaily(self , n): # günlük araba kiralama
       
        if n <= 0:
            print("pozitif deger gir")
            return None
        
        elif n > self.stock:
            print("suan elimizde {} kadar arac bulunamıyor".format(self.stock))
            return None
        else:
            self.now = datetime.datetime.now() # kiralamanın gerceklstigi zamanaı kaydederiz
            print(" rented a {}  vehicle for hourly at {} hours".format( n , self.now.hour))
            self.stock -= n #stoktaki araba sayısını kiralanmak istenen araba sayısından cıkarılıyor
            return self.now


    def returnVehicle(self , request , brand): # kiralama sonucu ödenecek miktar fonksiyonu
        car_h_price = 10
        card_price = car_h_price*8/10*24
        bike_h_price = 5
        bike_d_price = bike_h_price * 7 / 10*24

        rentaltime  , rentalbasis , numofvehicle = request
        bill = 0

        if brand == "car":
            if rentaltime and rentalbasis and numofvehicle:
                self.stock += numofvehicle
                now = datetime.datetime.now()
                rentalperiod = now - rentaltime

                if rentalbasis == 1:
                    bill =  rentalperiod.seconds/3600 * car_h_price*numofvehicle
                

# child class
class CarRent(VehicleRent):

    def __init__(self, stock):
        super().__init__(stock)
        pass

    def discount():
        pass


class BikeRent(VehicleRent):

    def __init__(self, stock):
        super().__init__(stock)

        pass


class Customer(object):

    def __init__(self):
        pass


    def requestVehicle(self):
        pass


    def returnVehicle(self):
        pass





