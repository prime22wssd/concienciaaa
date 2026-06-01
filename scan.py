import os
import random


bien = "bien"
mal = "mal"



with open("memoria.txt", "a+") as f:
    f.seek(0)
    memoria = f.read()

if memoria:
    print("Recuerdo esto:")
    print("Hola otra vez", memoria)


   
print("ohh holaaaa", memoria)
salud = input("como te sientes: ")

if salud == "bien":
    print("me alegra escuchar eso", memoria)
elif salud == mal:
     print("lo siento mucho", memoria)
     print("memoria guardada")


respuesta = input("ocupas ayuda: ")
if respuesta == "si":
          print("tranquilo no estas solo")
          juego = input("quieres jugar? ")
          if juego == "si":
            numero1 = int(input("elije un numero: "))
          numero2 = int(input("elije otro numero: "))
          adivina = int(input("cual de los dos es el mas alto? " ))
          if numero1 > numero2:
           print("el mas alto es{numero1}")
          elif numero1 < numero2:
           print("el mas alto es{numero2}")
          else:
           print("son lo mismo")
elif respuesta == "no":
        print("me alegra que no tengas problemas")

r = input("ya te sientes mejor? ")

if r == "si":
   print("me alegra que ya te sientas mejor")

elif r == "no":
  rr = input("que te gustaria hacer para que te sientas bien? ")
  if rr == "jugar":
   juego_elegido = input("que te gustaria jugar?")
  if juego_elegido == "adivinanzas":
    print("okey, juguemos")
    secreto = random.randint(1, 10)
    adivina = int(input("adivina el numero del 1 al 10: " ))
    if adivina == secreto:
        print("le atinaste felicidades")
    else:
        print("era {secreto}")
  elif juego_elegido == "gato":
    print("ooh, ese no lo vengo trayendo")

     
     

