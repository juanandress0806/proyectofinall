# PROYECTO FINAL 3 - CITAS VETERINARIAS
# Estudiante: Juan Andres Salazar

# ---------- Datos de las mascotas (listas paralelas) ----------
nombres = []
especies = []
responsables = []

# ---------- Datos de los horarios (posición 0 = 8:00 ... posición 3 = 11:00) ----------
horarios = ["8:00", "9:00", "10:00", "11:00"]
horas_validas = ["8", "9", "10", "11"]
cita_mascota = ["", "", "", ""]      # "" significa horario libre
cita_servicio = ["", "", "", ""]
cita_adicional = [0.0, 0.0, 0.0, 0.0]

# ---------- Servicios ----------
servicios = ["consulta", "vacunación", "baño"]
precios = [45000, 60000, 35000]

opcion = ""

while opcion != "8":
    print()
    print("===== VETERINARIA - CITAS =====")
    print("1. Registrar mascota")
    print("2. Consultar mascotas y buscar por nombre")
    print("8. Salir")
    opcion = input("Elige una opción: ")

    # ---------- 1. Registrar mascota ----------
    if opcion == "1":
        nombre = input("Nombre de la mascota: ").strip()
        especie = input("Especie: ").strip()
        responsable = input("Responsable: ").strip()

        if nombre == "" or especie == "" or responsable == "":
            print("No se puede dejar ningún dato vacío.")
        else:
            repetida = False
            for i in range(len(nombres)):
                if nombres[i].lower() == nombre.lower():
                    repetida = True

            if repetida:
                print("Ya existe una mascota registrada con ese nombre.")
            else:
                nombres.append(nombre)
                especies.append(especie)
                responsables.append(responsable)
                print("Mascota registrada:", nombre, "-", especie, "- Responsable:", responsable)

    # ---------- 2. Consultar mascotas y buscar por nombre ----------
    elif opcion == "2":
        if len(nombres) == 0:
            print("No hay mascotas registradas.")
        else:
            print("--- Mascotas registradas ---")
            for i in range(len(nombres)):
                print(i + 1, ".", nombres[i], "-", especies[i], "- Responsable:", responsables[i])

            buscar = input("Buscar por nombre (Enter para omitir): ").strip().lower()
            if buscar != "":
                encontradas = 0
                for i in range(len(nombres)):
                    if buscar in nombres[i].lower():
                        print("Encontrada:", nombres[i], "-", especies[i], "- Responsable:", responsables[i])
                        encontradas = encontradas + 1
                if encontradas == 0:
                    print("No se encontró ninguna mascota con ese nombre.")

    # ---------- 8. Salir ----------
    elif opcion == "8":
        print("Programa finalizado.")

    else:
        print("Opción no válida. Elige un número del 1 al 8.")
