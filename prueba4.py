vehiculos = []

def mostrarmenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar vehiculo")
    print("2. Buscar vehiculo")
    print("3. Eliminar vehiculo")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar vehiculos")
    print("6. Salir")

def agregarvehiculo(vehiculos):
    modelo = input("Ingrese el modelo a agregar: ").strip()
    if not modelo:
        print("No puede estar vacio.")
        return
    for vehiculo in vehiculos:
        if vehiculo["modelo"].lower() == modelo.lower():
            print("El vehiculo ya se encuentra registrado.")
            return
    try:
        año = int(input("Ingrese el año del vehiculo: "))
        if año <= 1900 or año > 2026:
            print("Ingrese un año valido.")
            return
    except ValueError:
        print("Opción invalida")
        return
    try:
        precio = float(input("Ingrese el precio del vehiculo: "))
        if precio <= 0:
            print("Ingrese un precio valido.")
            return
    except ValueError:
        print("Ingrese un precio valido.")
        return
    nuevo_vehiculo = {
        "modelo": modelo,
        "año": año,
        "precio": precio,
        "disponibilidad": "No disponible"
    }
    vehiculos.append(nuevo_vehiculo)
    print(f"Vehiculo {modelo} registrado exitosamente.")

def buscarvehiculo(vehiculos):
    if not vehiculos:
        print("Lista vacia.")
        return
    termino = input("Ingrese el termino a buscar: ").strip().lower()
    if not termino:
        print("La busqueda no puede estar vacia.")
        return
    coincidencias = [p for p in vehiculos if termino in p["modelo"].lower()]
    if not coincidencias:
        print(f"No se encontraron resultados para {termino}")
    else:
        print(f"\nSe hallaron {len(coincidencias)} resultado(s):")
        for idx, vehiculo in enumerate(coincidencias, start=1):
            print(f"{idx}. {vehiculo['modelo'].title()} {vehiculo['año']} {vehiculo['precio']} {vehiculo['disponibilidad']}")

def eliminar_vehiculo(vehiculos):
    if not vehiculos:
        print("Lista vacia.")
        return
    eliminar = input("Ingrese el modelo exacto que desea eliminar: ").strip().lower()
    if not eliminar:
        print("Ingrese un modelo valido.")
        return
    for i, vehiculo in enumerate(vehiculos):
        if vehiculo["modelo"].lower() == eliminar:
            print(f"\nSe eliminará el modelo {vehiculo['modelo'].title()}")
            confirmar = input("¿Confirma la eliminación? (S/N): ").strip().lower()
            if confirmar == "s" or confirmar == "si" or confirmar == "y" or confirmar == "yes":
                del vehiculos[i]
                print("Vehiculo eliminado exitosamente")
            else:
                print("Operación cancelada.")
                return
    else:
        print("Modelo no encontrado.")
        return

def actualizardisponibilidad(vehiculos):
    if not vehiculos:
        print("Lista vacia.")
        return
    for vehiculo in vehiculos:
        if vehiculo["año"] >= 2020:
            vehiculo["disponibilidad"] = "Disponible"
        elif vehiculo["año"] < 2020:
            vehiculo["disponibilidad"] = "No disponible"
    print("Disponibilidad de vehiculos actualizada correctamente.")

def mostrarvehiculos(vehiculos):
    if not vehiculos:
        print("La base de datos se encuentra vacia.")
        return
    print(f"--- Inventario ({len(vehiculos)} registros) ---")
    for idx, vehiculo in enumerate(vehiculos, start=1):
        print(f"{idx}. {vehiculo['modelo'].title()} ({vehiculo['año']}) ({vehiculo['precio']}) ({vehiculo['disponibilidad']})")
        