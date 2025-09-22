from importlib import import_module

# Importar las funciones desde los archivos con nombres que contienen números y guiones
ejercicio01_module = import_module("01-numeros-en-archivo")
ejercicio02_module = import_module("02-quijote")
ejercicio03_module = import_module("03-operaciones-en-conjuntos")
ejercicio04_module = import_module("04-padron-de-personas")

# Obtener las funciones específicas
ejercicio01 = ejercicio01_module.ejercicio01
ejercicio02 = ejercicio02_module.ejercicio02
ejercicio03 = ejercicio03_module.ejercicio03
ejercicio04 = ejercicio04_module.ejercicio04

def main():
    while True:
        print("=== MENÚ PRINCIPAL ===")
        print("1. Ejecutar Ejercicio 01 (números)")
        print("2. Ejecutar Ejercicio 02 (Quijote)")
        print("3. Ejecutar Ejercicio 03 (operaciones con conjuntos)")
        print("4. Ejecutar Ejercicio 04 (padrón de personas)")
        print("0. Salir")

        opcion = input("Elija una opción: ")

        if opcion == "1":
            ejercicio01()
        elif opcion == "2":
            ejercicio02("quijote.txt", "words_alpha.txt")
        elif opcion == "3":
            ejercicio03()
        elif opcion == "4":
            ejercicio04()
        elif opcion == "0":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intente de nuevo.\n")

if __name__ == "__main__":
    main()