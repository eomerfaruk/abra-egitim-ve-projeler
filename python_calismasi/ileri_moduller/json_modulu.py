import json


person_string = '{"name":"ali" , "languages":["python", "c#"]}'

"""
print(person_string)
person_dict = json.loads(person_string) # string'i dict'e cevirir
print(person_dict)
print(type(person_string))
print(type(person_dict))
"""

# json dict verileri dosyadan alınır
"""
with open("person.json") as file: # json dosyası acılır ve 
    data = json.load(file) # json dosyasındaki dict yapılı veriler alınır  
    print(data["name"])
    print(type(data))
"""

person_dict = {

    "name" : "ali",
    "languages":["python" , "c#"]
}

"""
# dict'ten json stringe cevirme
result = json.dumps(person_dict) # dict tipini string hale cevirir
print(result)
print(type(result))
"""

"""
#json a kaydetme
with open("person.json","w") as file: # json dosyası yazma modunda acılır
    json.dump(person_dict , file) # json dosyasına  dict verisi yazılır
"""



person_dict = json.loads(person_string)
print(person_dict)




