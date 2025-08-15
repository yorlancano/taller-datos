def decimal_a_binario(decimal):
    """Convierte un número decimal (entero) a binario (cadena)."""
    if decimal == 0:
        return "0"
    binario = ""
    while decimal > 0:
        binario = str(decimal % 2) + binario
        decimal //= 2
    return binario


def binario_a_decimal(binario):
    """Convierte un número binario (cadena) a decimal (entero)."""
    decimal = 0
    for i, digito in enumerate(binario[::-1]):
        decimal += int(digito) * (2 ** i)
    return decimal


# Ejemplos de uso
num_decimal = 25
num_binario = "11001"

print(f"{num_decimal} en binario es {decimal_a_binario(num_decimal)}")
print(f"{num_binario} en decimal es {binario_a_decimal(num_binario)}")
