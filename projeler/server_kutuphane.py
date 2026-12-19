
import zmq
import time

context = zmq.Context() # olustuurlan tüm soketleri tutan bir kapsayıcı

server = context.socket(zmq.REP) # yanıt veren bir sunucu soketi olusturuldu
server.bind("tcp://*:5555") # sunucu soketi baglanır 


while True:
    # mesaj okunmaya baslanır
    message = server.recv() #sokete gelen veriyi alır
    print(f"recieved: {message}")
    time.sleep(1)

    server.send_string("world") # baglanan istemciye mesaj gönderilir

    
    


