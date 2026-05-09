
equipos = {
    "Laptop Dell": {
        "disponible": True,
        "prestamos": []
    },

    "Proyector Epson": {
        "disponible": True,
        "prestamos": []
    },

    "Tablet Samsung": {
        "disponible": True,
        "prestamos": []
    }
}



#  Mostrar equipos
def mostrar_equipos():
    for nombre, datos in equipos.items():
        if datos["disponible"]:
            estado = "Disponible"
        else:
            estado = "Prestado"
        print(f"{nombre} --> {estado}")


#  Registrar préstamo
def registrar_prestamo():
    mostrar_equipos()
    equipo = input("\nIngrese el nombre exacto del equipo: ")
    if equipo not in equipos:
        print("El equipo no existe.")
        return

    if not equipos[equipo]["disponible"]:
        print(" El equipo ya esta prestado.")
        return
    usuario = input("Ingrese el nombre del usuario: ")
    fecha = input("Ingrese la fecha del prestamo: ")

    prestamo = (usuario, fecha)
    equipos[equipo]["prestamos"].append(prestamo)
    equipos[equipo]["disponible"] = False

    print("Prestamo registrado exitosamente.")



# Devolver equipo
def devolver_equipo():
    equipo = input("Ingrese el nombre exacto del equipo: ")
    if equipo not in equipos:
        print("El equipo no existe.")
        return
    if equipos[equipo]["disponible"]:
        print(" El equipo ya está disponible.")
        return

    equipos[equipo]["disponible"] = True

    print("Equipo devuelto correctamente.")



# Ver historial de préstamos
def ver_historial():
    for nombre, datos in equipos.items():
        print(f"\n Equipo: {nombre}")
        if len(datos["prestamos"]) == 0:
            print("Sin prestamos registrados.")
        else:
            for prestamo in datos["prestamos"]:
                usuario = prestamo[0]
                fecha = prestamo[1]
                print(f"Usuario: {usuario} | Fecha: {fecha}")



# Agregar nuevo equipo
def agregar_equipo():
    nuevo_equipo = input("Ingrese el nombre del nuevo equipo: ")
    if nuevo_equipo in equipos:
        print("El equipo ya existe.")
        return
    equipos[nuevo_equipo] = {
        "disponible": True,
        "prestamos": []
    }

    print("Equipo agregado correctamente.")

#  Menú
def menu():
    while True:

        print("1. Ver equipos")
        print("2. Registrar prestamo")
        print("3. Devolver equipo")
        print("4. Ver historial")
        print("5. Agregar equipo")
        print("6. Salir")

        opcion = input("\nSeleccione una opcion: ")

        if opcion == "1":
            mostrar_equipos()

        elif opcion == "2":
            registrar_prestamo()

        elif opcion == "3":
            devolver_equipo()

        elif opcion == "4":
            ver_historial()

        elif opcion == "5":
            agregar_equipo()

        elif opcion == "6":
            print("Saliendo.")
            break

        # Opción inválida
        else:
            print("Opción inválida. Intente nuevamente.")




menu()