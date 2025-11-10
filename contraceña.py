import random
contraceña = "3333222178lmnkogtunhgqa555"
longitud = int(input("ingrese la longitud de la contraseña"))
password = ""
for i in range (longitud):
    password += random.choice(contraceña) 
print("esta es tu contraseña", password)
