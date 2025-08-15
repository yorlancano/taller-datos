import random

def adivinar_numero():
    numero_secreto = random.randint(1, 20)
    intentos = 0

    print("¡Bienvenido al juego de adivinar el número!")
    print("He pensado un número entre 1 y 20. Intenta adivinarlo.\n")

    while True:
        try:
            numero_usuario = int(input("Introduce tu número: "))
            intentos += 1

            if numero_usuario < 1 or numero_usuario > 20:
                print("El número debe estar entre 1 y 20.")
                continue

            if numero_usuario < numero_secreto:
                print("El número que buscas es MAYOR.")
            elif numero_usuario > numero_secreto:
                print("El número que buscas es MENOR.")
            else:
                print(f"¡Correcto! El número era {numero_secreto}.")
                print(f"Lo lograste en {intentos} intento(s).")
                break
        except ValueError:
            print("Por favor, introduce un número válido.")

# Ejecutar
adivinar_numero()
