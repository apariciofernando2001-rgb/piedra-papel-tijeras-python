# Desafio 
# Se puede colocar el nombre en la segunda solicitud
# Lo ingresado por el usuario sea lowerCase de tal forma de comparar minúscula con minúscula
# Más de 1 turno con el bucle while 

from ast import While
from tkinter import W, wantobjects


nombre1 = input("Cómo se llamará el jugador1?: ")
nombre2 = input("Cómo se llamará el jugador2?: ")

opciones = ["piedra", "papel", "tijeras"]
seguir_jugando = "s"

while seguir_jugando == "s" or seguir_jugando == "si":

    jugador1 = ""
    while jugador1 not in opciones:
        jugador1 = input(f"Hola {nombre1}! Qué eliges? Piedra, papel o tijeras?: ").lower()
        if jugador1 not in opciones:
            print("Opción inválida. Escribí piedra, papel o tijeras.")

    jugador2 = ""
    while jugador2 not in opciones:
        jugador2 = input(f"Hola {nombre2}! Qué eliges? Piedra, papel o tijeras?: ").lower()
        if jugador2 not in opciones:
            print("Opción inválida. Escribí piedra, papel o tijeras.")

    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

    if jugador1 == jugador2:
        print("Ha sido un empate!")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado:", nombre1)
    else:
        print("Ha ganado:", nombre2)

    seguir_jugando = input("Quieren jugar otra vez? (s/n): ").lower()