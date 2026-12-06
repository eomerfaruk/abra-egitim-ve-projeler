

hesapA = {

    "ad" : "omer faruk",
    "hesapno" : "123456",
    "bakiye" : 3000 , 
    "ekhesap" : 2000
}


hesapB = {

    "ad": "mehmet erdem",
    "hesapno" : "124568",
    "bakiye" : 2000,
    "ekhesap" : 2000
}

def paraCek(hesap , miktar):

    print(f" merhaba {hesap["ad"]}")

    if hesap["bakiye"] >= miktar:
        print("paranızı alabilirsiniz")
        hesap["bakiye"] = hesap["bakiye"] - miktar

    else:
        toplam = hesap["bakiye"] + hesap["ekhesap"]

        if toplam >= miktar:
            ekhesapkullanimi = input ("ek hesap kullanılsınmı (e/h)")

            if ekhesapkullanimi == "e":
                print("ek hesaptaki hesabınızdanda para cekilecektir")
                
                ek_hesap_cekilecek_para = miktar - hesap["bakiye"]
                hesap["ekhesap"] =  hesap["ekhesap"] - ek_hesap_cekilecek_para
                hesap["bakiye"] = 0
                print(f" sayın {hesap["ad"]} , toplam paranız {hesap["bakiye"] + hesap["ekhesap"]}  ")

            else:
                print(f" { hesap["hesapno"] } lu hesabınızda {hesap["bakiye"] +hesap["ekhesap"] }bulunmaktadır  ")    

        else:
            print("yetersiz bakiye")


def bakiye_sorgula(hesap):

    print(f"{hesap["hesapno"]} nolu hesabınızda {hesap["bakiye"]} l bulunmaktadır . ek hesap ise { hesap["ekhesap"]} tl bulunmaktadır ")

paraCek(hesapA , 4000)
bakiye_sorgula(hesapA)
paraCek(hesapA , 1000)
