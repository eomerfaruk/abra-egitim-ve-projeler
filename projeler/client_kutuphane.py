import zmq
import time
import PyQt5

context = zmq.Context()

client = context.socket(zmq.REQ) # client soketi olusturuldu
print("sunucuya baglanıyor")

client.connect("tcp://localhost:5555") #sunucuyu bu client soketi bağlanır

count =  0

while True: # mesajı kac kez aldıgı yazılacak
    

    print(f" sending request {count}")
    client.send_string("hello") # istemci (client) tarafından sunucuya mesaj gönderilir

    message = client.recv() #sunucudan gelecek mesajı alır ve degişkene atar
    print(f"received reply {message} ")
