from prueba4 import *

vehiculos= []

while True:
    try:
        mostrarmenu()
        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            agregarvehiculo(vehiculos)
        elif opcion == 2:
            buscarvehiculo(vehiculos)
        elif opcion == 3:
            eliminar_vehiculo(vehiculos)
        elif opcion == 4:
            actualizardisponibilidad(vehiculos)
        elif opcion == 5:
            mostrarvehiculos(vehiculos)
        elif opcion == 6:
            print("Muchas gracias por usar nuestro software. Saliendo...")
            break
        else:
            print("Ingrese una opción valida.")
    except ValueError:
        print("Ingrese una opción valida")