
import zmq
import time
import json
import os 

context = zmq.Context() # olustuurlan tüm soketleri tutan bir kapsayıcı

server = context.socket(zmq.REP) # yanıt veren bir sunucu soketi olusturuldu
server.bind("tcp://*:5555") # sunucu soketi baglanır 

kutuphane = []


while True:
    # mesaj okunmaya baslanır
    message = server.recv_json() #sokete gelen veriyi alır

    if message["secim"] == 1:

        if os.path.exists("kutuphane.json"):
            
            with open("kutuphane.json", "r", encoding="utf-8") as file:
                kutuphane = json.load(file) # dosyadaki json verisini okur
    
        yeni_kitap = {
        "ad": message["ad"],
        "isbn": message["isbn"],
        "adet": message["adet"]
        }

        kutuphane.append(yeni_kitap) # yeni kitap listeye eklenir

        # JSON dosyasına kaydet
        with open("kutuphane.json", "w", encoding="utf-8") as file:
            json.dump(kutuphane, file, ensure_ascii=False, indent=4) # güncellenmis liste json dosyasına yazar
        
        server.send_json({"durum" : "kitap basarıyla gönderdi"})
    
    elif message["secim"] == 2:

        iskitap = False
           
        for kitap in kutuphane:
            
            if kitap["ad"] == message["arama"]:
                iskitap = True
                print("kitap bulundu")
                server.send_json(message)    
                break

        if kitap != True:
            server.send_json({"durum" : "kitap yok "})
            
    elif message["secim"] == 3:
        server.send_json(kutuphane)
      
    elif message["secim"] == 4:

        iskitap = False
        verilecek_kitap
        for kitap in kutuphane:

            if message["ad"] == kitap["ad"]:
                iskitap = True
                verilecek_kitap = kitap

                if kitap["adet"] >= message["adet"]:
                    
                    kitap["adet"] -= message["adet"]
                                       
                    kutuphane.append({"ad":kitap["ad"] ,"ibsn":kitap["ibsn"] , "adet" : kitap["adet"]})
                    
                    with open("kutuphane.json", "r", encoding="utf-8") as file:
                        kutuphane = json.load(file) # dosyadaki json verisini okur
                                        
                    with open("kutuphane.json", "w", encoding="utf-8") as file:
                        json.dump(kutuphane, file, ensure_ascii=False, indent=4) # güncellenmis liste json dosyasına yazar                
                    
                    server.send_json(kitap)

                else:
                    server.send_json({"durum": "fazla adet girildi"})
            
        
    
    elif message["secim"] == 5:
        isTrue = False
        for kitap in kutuphane:
        
            if kitap["ad"] == message["ad"]:
                isTrue = True
                kitap["adet"] += message["adet"]
                with open("kutuphane.json", "r", encoding="utf-8") as file:
                    kutuphane = json.load(file) # dosyadaki json verisini okur
                                                        
                with open("kutuphane.json", "w", encoding="utf-8") as file:
                    json.dump(kutuphane, file, ensure_ascii=False, indent=4) # güncellenmis liste json dosyasına yazar                

                server.send_json({"durum":"basarılı transfer" })                    
                break 

        if isTrue != True:
            server.send_json({"durum": "hatalı kıtap adı"})
    
    elif message["secim"] == 6 :
        server.send_json({"durum":"cikis"})

    server.send_json(message) # baglanan istemciye mesaj gönderilir

    
    


