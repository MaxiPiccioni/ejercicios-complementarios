'''
Diccionarios
Padrón de personas
El archivo personas.csv contiene un padrón de personas a razón de una persona por línea y en cada una separadas con comas el documento, 
nombre, apellido y edad. Desarrollar un programa en python que lea el archivo y guarde todo su contenido en un diccionario indexado por
 documento. Luego el programa debe ofrecer un menú con las siguientes opciones:

Búsqueda por documento: que solicite un documento y si lo encuentra muestre todos los datos de la persona encontrada y un mensaje 
adecuado si no la encuentra.

Búsqueda por apellido: que solicite un apellido y muestre por pantalla todos los datos de todas las personas cuyo apellido 
sea igual al ingresado.

Mostrar el promedio de edades de todos.
'''

import csv

def cargar_padron(nombre_archivo="personas.csv"):
    """Carga el archivo personas.csv en un diccionario indexado por documento."""
    padron = {}
    with open(nombre_archivo, "r", encoding="utf-8") as f:
        lector = csv.reader(f)
        for documento, nombre, apellido, edad in lector:
            padron[documento] = {
                "nombre": nombre,
                "apellido": apellido,
                "edad": int(edad)
            }
    return padron

def buscar_por_documento(padron, documento):
    persona = padron.get(documento)
    if persona:
        print(f"Documento: {documento}, Nombre: {persona['nombre']}, Apellido: {persona['apellido']}, Edad: {persona['edad']}")
    else:
        print("❌ No se encontró una persona con ese documento.")

def buscar_por_apellido(padron, apellido):
    encontrados = [ (doc, datos) for doc, datos in padron.items() if datos["apellido"].lower() == apellido.lower() ]
    if encontrados:
        for doc, datos in encontrados:
            print(f"Documento: {doc}, Nombre: {datos['nombre']}, Apellido: {datos['apellido']}, Edad: {datos['edad']}")
    else:
        print("❌ No se encontró ninguna persona con ese apellido.")

def promedio_edades(padron):
    if not padron:
        print("El padrón está vacío.")
        return
    edades = [datos["edad"] for datos in padron.values()]
    promedio = sum(edades) / len(edades)
    print(f" Promedio de edades: {promedio:.2f}")

def ejercicio04():
    padron = cargar_padron()

    while True:
        print("\n=== MENÚ Padrón de Personas ===")
        print("1. Búsqueda por documento")
        print("2. Búsqueda por apellido")
        print("3. Mostrar promedio de edades")
        print("0. Salir")

        opcion = input("Elija una opción: ").strip()

        if opcion == "1":
            doc = input("Ingrese el documento: ").strip()
            buscar_por_documento(padron, doc)
        elif opcion == "2":
            ape = input("Ingrese el apellido: ").strip()
            buscar_por_apellido(padron, ape)
        elif opcion == "3":
            promedio_edades(padron)
        elif opcion == "0":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    ejercicio04()
