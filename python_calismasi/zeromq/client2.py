import zmq
import time


context = zmq.Context()

client2 = context.socket(zmq.REQ) # client soketi olusturuldu
print("sunucuya baglanıyor")

client2.connect("tcp://localhost:5555") #sunucuyu bu client soketi bağlanır

count =  0

while True: # mesajı kac kez aldıgı yazılacak
    count += 1
    print(f" sending request {count}")
    client2.send_string("hello from 2nd client") # istemci (client) tarafından sunucuya mesaj gönderilir

    message = client2.recv() #sunucudan gelecek mesajı alır ve degişkene atar
    print(f"received reply {message} ")
