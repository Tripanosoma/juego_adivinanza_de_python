import random

numero_secreto = random.randint(1,100)
cantidad_intentos = 0
cantidad_maxima = 5
adivinado = False

print("Bienvenido al juego de adivinar el número secreto!")

while not adivinado and cantidad_intentos < cantidad_maxima:
    entrada = input("introduce un numero del cero del 1 al 99: ") # TODO: convertir a número
    numero = int(entrada)
    if numero == numero_secreto:
        print("Felicitaciones has adivinado el número secreto!")
        adivinado = True
    elif numero < numero_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")
    cantidad_intentos += 1
if not cantidad_intentos < cantidad_maxima:
    print("No has podido adivinar dentro de los 5 intentos")