'''
Practico operaciones de conjuntos. 
Palabras Únicas: Toma una cadena como entrada y crea un conjunto que contenga las palabras únicas presentes en esa cadena. 

Palabras Comunes: Dados dos textos, encuentra las palabras que son comunes en ambos textos utilizando conjuntos.

Elementos Únicos en Listas: Toma dos listas y crea un conjunto que contenga los elementos que son únicos en 
ambas listas (no presentes en la otra lista).

'''

def palabras_unicas(cadena):
    """Devuelve un conjunto con las palabras únicas en la cadena."""
    return set(cadena.lower().split())

def palabras_comunes(texto1, texto2):
    """Devuelve las palabras que están en ambos textos."""
    return set(texto1.lower().split()) & set(texto2.lower().split())

def elementos_unicos_listas(lista1, lista2):
    """Devuelve los elementos que son únicos en ambas listas (diferencia simétrica)."""
    return set(lista1) ^ set(lista2)

def ejercicio03():
    print("=== EJERCICIO 03: Operaciones con conjuntos ===")

    # 1. Palabras únicas
    texto = input("Ingrese un texto: ")
    print("Palabras únicas:", palabras_unicas(texto))

    # 2. Palabras comunes
    t1 = input("\nTexto 1: ")
    t2 = input("Texto 2: ")
    print("Palabras comunes:", palabras_comunes(t1, t2))

    # 3. Elementos únicos en listas
    l1 = input("\nLista 1 (valores separados por coma): ").split(",")
    l2 = input("Lista 2 (valores separados por coma): ").split(",")
    print("Elementos únicos en ambas listas:", elementos_unicos_listas(l1, l2))
    