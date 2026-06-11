from tablas.tablas import TABLAS
from core.menu import menu_principal
from core.interpolador import interpolar_fila
from core.impresor import mostrar_resultado

while True:

    opcion = menu_principal()
    if opcion not in ["1", "2", "3"]:
        print("\nOpción inválida.")
        print("Cerrando programa...")
        break

    if opcion == "1":

        print("\nTablas disponibles:")

        for nombre in TABLAS:
            print("-", nombre)

        nombre_tabla = input("\nSeleccione tabla: ").upper()

        if nombre_tabla not in TABLAS:

            print("\nLa tabla seleccionada no existe.")

            input("\nPresione ENTER para volver al menú principal...")
            continue

        tabla = TABLAS[nombre_tabla]

        print("\nPropiedades:")

        for columna in tabla["columnas"]:
            print("-", columna)

        propiedad = input("\nPropiedad conocida: ")

        if propiedad not in tabla["columnas"]:
            
            print("\nLa propiedad ingresada no existe.")
            input("\nPresione ENTER para volver al menú principal...")
            continue

        valor = float(input("Valor: "))

        resultado = interpolar_fila(tabla, propiedad, valor)

        mostrar_resultado(resultado)

        input("\nENTER para continuar...")

    elif opcion == "2":

        print()

        for nombre, tabla in TABLAS.items():

            print(nombre, "-", tabla["nombre"])

        input("\nENTER para continuar...")

    elif opcion == "3":

        break
