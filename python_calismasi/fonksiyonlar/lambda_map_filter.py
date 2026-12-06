

def square(num):
    return num **2


result = square(2)
print(result)

numbers = [1,3,5,9]

result = list(map(square , numbers)) # olusturlan listeyi fınksiyona map işlemi ile butun elemanlara sırayla fonksiyon işleminden gecirilir

print(result)


for a in map(square , numbers):
    print(a)



result = list(map(lambda x: x**2 , numbers))    

print(result)