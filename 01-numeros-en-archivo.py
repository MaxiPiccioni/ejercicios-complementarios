'''
Del archivo numeros.txt que contiene un número entero por cada línea, generar un conjunto que contenga 
todos los números del archivo y desde el conjunto calcular e informar:

Cantidad de números no repetidos
Suma de todos los números
Cantidad de impares
Promedio de pares

'''

def ejercicio01():
    # Leer el archivo y convertir cada línea en entero
    # Abre el archivo, lee cada línea, elimina espacios en blanco y convierte a enteros
    with open("numeros.txt", "r") as f:
        numeros = [int(line.strip()) for line in f if line.strip()]

    # Generar el conjunto de números, eliminando duplicados
    conjunto = set(numeros)

    # Calcular resultados
    cantidad_no_repetidos = len(conjunto)
    suma_total = sum(conjunto)
    # Recorre el conjunto y suma uno cada vez que encuentra un número impar
    cantidad_impares = sum(1 for n in conjunto if n % 2 != 0)
    # Filtra los números pares y calcula su promedio, redondeado a dos decimales
    pares = [n for n in conjunto if n % 2 == 0]
    promedio_pares = round(sum(pares) / len(pares) if pares else 0, 2)

    # Informar resultados
    print("Cantidad de números no repetidos:", cantidad_no_repetidos)
    print("Suma de todos los números:", suma_total)
    print("Cantidad de impares:", cantidad_impares)
    print("Promedio de pares:", promedio_pares)

