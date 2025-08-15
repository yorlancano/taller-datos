import math

def calculadora_cientifica():
    print("Funciones disponibles:")
    print("1. Seno (sin)")
    print("2. Coseno (cos)")
    print("3. Tangente (tan)")
    print("4. Exponencial (exp)")
    print("5. Logaritmo neperiano (log)")

    # Pedir valor al usuario
    valor = int(input("Introduce un número entero positivo: "))
    
    # Elegir función
    opcion = input("Introduce la función a aplicar (sin, cos, tan, exp, log): ").lower()

    # Diccionario de funciones
    funciones = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "exp": math.exp,
        "log": math.log
    }

    if opcion not in funciones:
        print("Opción no válida.")
        return

    print(f"\nTabla de resultados para {opcion} desde 1 hasta {valor}:\n")
    print("{:<10} {:<20}".format("n", f"{opcion}(n)"))
    print("-" * 30)

    for n in range(1, valor + 1):
        resultado = funciones[opcion](n)
        print("{:<10} {:<20.6f}".format(n, resultado))

calculadora_cientifica()
