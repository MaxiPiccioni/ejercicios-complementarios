'''
Practico del quijote
Procesamiento de palabras del Quijote
Tomando el texto del libro "El Quijote de La Mancha" y el diccionario del idioma inglés calcular e informar

Cantidad de palabras únicas (sin repetición) del libro.

Cantidad de palabras del diccionario.

Cantidad de palabras del libro que no existen en el diccionario.

Listado ordenados de todas las palabras que no existen.
'''

def ejercicio02(quijote_file="quijote.txt", diccionario_file="words_alpha.txt"):
    # Leer el Quijote
    with open(quijote_file, "r", encoding="utf-8", errors="ignore") as f:
        palabras_quijote = f.read().lower().split()

    # Leer diccionario (una palabra por línea)
    with open(diccionario_file, "r", encoding="utf-8", errors="ignore") as f:
        diccionario = {line.strip().lower() for line in f if line.strip()}

    # Conjunto de palabras únicas del Quijote
    conjunto_quijote = set(palabras_quijote)

    # Palabras que no están en el diccionario
    faltantes = sorted(conjunto_quijote - diccionario)

    # Resultados
    print("=== Ejercicio 02 ===")
    print("Cantidad de palabras únicas del libro:", len(conjunto_quijote))
    print("Cantidad de palabras del diccionario:", len(diccionario))
    print("Cantidad de palabras del libro que NO existen en el diccionario:", len(faltantes))
    #print("\nListado ordenado de palabras que no existen en el diccionario:")
    #for palabra in faltantes:
       # print(palabra)
    print()
