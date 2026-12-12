import json
import os


class User:
    def __init__(self , username , password , email):
        self.username = username
        self.password = password
        self.email = email
        
class UserRepository:
    def __init__(self):
        self.users = []
        self.isLoggedIn = False
        self.currentUser = {}

        # load users from .json file

        self.loadUsers()

    def loadUsers(self): #json dosyasından alınan user bilgileri dict seklinde list'e ekler

        if os.path.exists("users.json"): #  dosya yolunda belirtilen dosya varmı diye sorgulanır
            with open("users.json","r" , encoding="utf-8") as file :
                
                users = json.load(file) # json dosyasındaki  json dict yapılı bilgileri alırız
                for user in users :
                    user  = json.loads(user) # alınan  veriler dict yapısına cevrilir
                    newUser = User(username = user['username'] , password = user["password"] , email = user["email"] )
                    self.users.append(newUser)

            print(self.users)
            
     #kullanıcı olusturma islemi
    def register(self , user : User):  
       
        self.users.append(user)
        self.savetoFile()
        print("kullanıcı olusturuldu")
        
    def login(self , username , password):

        for user in self.users:
            if user.username == username and user.password == password :
                
                self.isLoggedIn = True
                self.currentUser = user
                print("login yapıldı")
                break

    def savetoFile(self):
       
        liste =[]

        for user in self.users: # User classsından uretilen objelerin  bulundugu liste döngüye sokulur
            liste.append(json.dumps(user.__dict__)) # hepsi teker teker sözlük yapısına cevrilir sonra json metnine cevrilir
        
        with open("users.json" , "w" ) as file :# json dosyası yazma modunda acılır
            json.dump(liste , file)  # str yapılan user nesneleri dosyaya eklenir

    def logout(self):
        
        self.isLoggedIn = False
        self.currentUser = {}
        print("cıkıs yapıldı")

    def identity(self):

        if self.isLoggedIn :
    
            print(f"usrname : {self.currentUser["username"]}")
        else :        
            print(" giris yapilmadi " )
        


repository = UserRepository()

while True:

    print("menu".center(50,'*'))
    secim = input(" 1 - register\n2 - login\n3 - logout\n4 - identity\n5 - exit \n ")
    
    if secim == "5":
        break

    else:
        if secim == "1":
            
            username = input(" username : ")
            password = input(" password : ")
            email = input(" email  : ")
            user = User(username , password , email)
            repository.register(user)

            print(repository.users)
        
        elif secim == "2":

            username = input("username : ")
            password = input("password : ")
            repository.login(username , password)
        
        elif secim == "3":

            repository.logout()
        
        elif secim == "4":
        
            repository.identity()
        
        else: 
            print("yanlis secim ")

