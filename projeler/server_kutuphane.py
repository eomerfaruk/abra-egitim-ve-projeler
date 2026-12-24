
import zmq
import time
import json
import os 

context = zmq.Context() # olustuurlan tüm soketleri tutan bir kapsayıcı

server = context.socket(zmq.REP) # yanıt veren bir sunucu soketi olusturuldu
server.bind("tcp://*:5555") # sunucu soketi baglanır 

kutuphane = []

if os.path.exists("kutuphane.json"):
    
    with open("kutuphane.json", "r", encoding="utf-8") as file:
        kutuphane = json.load(file)
else:
    kutuphane = []

while True:
    # mesaj okunmaya baslanır
    message = server.recv_json() #sokete gelen veriyi alır


    if message["secim"] == 1:
    
        yeni_kitap = {
            "ad": message["ad"],
            "isbn": message["isbn"],
            "adet": message["adet"]
        }

        if yeni_kitap["adet"] <= 0:
            server.send_json({"durum": "gecersiz adet"})

        else:
            iskitap = False

            for kitap in kutuphane:

                if kitap["isbn"] == yeni_kitap["isbn"]:
                    kitap["adet"] += yeni_kitap["adet"]
                    iskitap = True
                    break

            if iskitap == False:
                kutuphane.append(yeni_kitap)

            with open("kutuphane.json", "w", encoding="utf-8") as file:
                json.dump(kutuphane, file, ensure_ascii=False, indent=4)

            server.send_json({"durum": "kitap basariyla eklendi"})


    elif message["secim"] == 2:

        iskitap = False
           
        for kitap in kutuphane:
            
            if kitap["ad"] == message["arama"]:
                iskitap = True
                print("kitap bulundu")
                server.send_json(kitap)    
                break

        if iskitap != True:
            server.send_json({"durum" : "kitap yok "})
            
    elif message["secim"] == 3:
        server.send_json(kutuphane)
                  
    elif message["secim"] == 4:
    
        iskitap = False

        for kitap in kutuphane:

            if kitap["ad"].lower() == message["ad"].lower():

                iskitap = True

                if message["adet"] <= 0:
                    server.send_json({"durum": "gecersiz adet"})

                elif kitap["adet"] >= message["adet"]:
                    kitap["adet"] -= message["adet"]

                    with open("kutuphane.json", "w", encoding="utf-8") as file:
                        json.dump(kutuphane, file, ensure_ascii=False, indent=4)

                    server.send_json(kitap)

                else:
                    server.send_json({"durum": "yetersiz kitap adedi"})

                break

        if iskitap == False:
            server.send_json({"durum": "kitap bulunamadi"})    
    
    

    elif message["secim"] == 5:

        iskitap = False

        for kitap in kutuphane:

            if kitap["ad"].lower() == message["ad"].lower():

                iskitap = True

                if message["adet"] <= 0:
                    server.send_json({"durum": "gecersiz adet"})

                else:

                    kitap["adet"] += message["adet"]

                    with open("kutuphane.json", "w", encoding="utf-8") as file:
                        json.dump(kutuphane, file, ensure_ascii=False, indent=4)

                    server.send_json({"durum": "iade basarili"})
                break

        if iskitap == False:
            server.send_json({"durum": "hatali kitap adi"})
            

    elif message["secim"] == 6 :
        server.send_json({"durum":"cikis"})
        break

   

    
    


