def elegir_pizza():
    print("Bienvenido a la Pizzería Bella Napoli ")
    tipo = input("¿Quieres una pizza vegetariana? (sí/no): ").strip().lower()

    # Ingredientes base
    ingredientes_base = ["mozzarella", "tomate"]

    if tipo == "sí" or tipo == "si":
        ingredientes = ["pimiento", "tofu"]
        es_vegetariana = True
    elif tipo == "no":
        ingredientes = ["peperoni", "jamón", "salmón"]
        es_vegetariana = False
    else:
        print("Opción no válida. Debes escribir 'sí' o 'no'.")
        return

    # Mostrar ingredientes disponibles
    print("\nIngredientes disponibles:")
    for i, ing in enumerate(ingredientes, start=1):
        print(f"{i}. {ing}")

    # Elegir ingrediente
    try:
        opcion = int(input("Elige un ingrediente (número): "))
        if opcion < 1 or opcion > len(ingredientes):
            print("Número no válido.")
            return
        ingrediente_elegido = ingredientes[opcion - 1]
    except ValueError:
        print("Debes introducir un número.")
        return

    # Ingredientes finales
    ingredientes_finales = ingredientes_base + [ingrediente_elegido]

    # Resumen del pedido final
    print("\nResumen de tu pedido:")
    if es_vegetariana:
        print("Pizza vegetariana")
    else:
        print("Pizza no vegetariana")

    print("Ingredientes:", ", ".join(ingredientes_finales))


elegir_pizza()
