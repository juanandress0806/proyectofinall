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
    print("3. Agendar cita")
    print("4. Mostrar agenda")
    print("5. Modificar responsable de una mascota")
    print("6. Cancelar cita")
    print("7. Resumen")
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

    # ---------- 3. Agendar cita ----------
    elif opcion == "3":
        nombre = input("Nombre de la mascota: ").strip()

        pos = -1
        for i in range(len(nombres)):
            if nombres[i].lower() == nombre.lower():
                pos = i

        if pos == -1:
            print("La mascota no está registrada.")
        else:
            tiene_cita = False
            for j in range(4):
                if cita_mascota[j] == nombres[pos]:
                    tiene_cita = True

            if tiene_cita:
                print("Esa mascota ya tiene una cita activa.")
            else:
                print("--- Horarios ---")
                for j in range(4):
                    if cita_mascota[j] == "":
                        print(horarios[j], "- libre")
                    else:
                        print(horarios[j], "- ocupado")

                hora = input("Hora de la cita (8, 9, 10 u 11): ").strip()
                while hora not in horas_validas:
                    hora = input("Hora no válida. Elige 8, 9, 10 u 11: ").strip()
                h = int(hora) - 8

                if cita_mascota[h] != "":
                    print("Ese horario ya está ocupado.")
                else:
                    print("--- Servicios ---")
                    print("1. Consulta ($45.000)")
                    print("2. Vacunación ($60.000)")
                    print("3. Baño ($35.000)")
                    servicio = input("Elige el servicio (1, 2 o 3): ").strip()
                    while servicio not in ["1", "2", "3"]:
                        servicio = input("Opción no válida. Elige 1, 2 o 3: ").strip()
                    s = int(servicio) - 1

                    texto = input("Costo adicional (puede ser 0): ").strip().replace(",", ".")
                    while not texto.replace(".", "", 1).isdigit():
                        texto = input("Valor no válido. Costo adicional (puede ser 0): ").strip().replace(",", ".")
                    adicional = float(texto)

                    cita_mascota[h] = nombres[pos]
                    cita_servicio[h] = servicios[s]
                    cita_adicional[h] = adicional
                    total = precios[s] + adicional

                    print("Cita agendada:")
                    print("Mascota:", nombres[pos])
                    print("Servicio:", servicios[s])
                    print("Responsable:", responsables[pos])
                    print("Horario:", horarios[h])
                    print("Costo total:", total)

    # ---------- 4. Mostrar agenda ----------
    elif opcion == "4":
        print("--- Agenda del día ---")
        for j in range(4):
            if cita_mascota[j] == "":
                print(horarios[j], "- libre")
            else:
                responsable = ""
                for k in range(len(nombres)):
                    if nombres[k] == cita_mascota[j]:
                        responsable = responsables[k]

                precio = 0
                for k in range(3):
                    if servicios[k] == cita_servicio[j]:
                        precio = precios[k]
                total = precio + cita_adicional[j]

                print(horarios[j], "- Mascota:", cita_mascota[j], "| Servicio:", cita_servicio[j],
                      "| Responsable:", responsable, "| Costo total:", total)

    # ---------- 5. Modificar responsable ----------
    elif opcion == "5":
        nombre = input("Nombre de la mascota: ").strip()

        pos = -1
        for i in range(len(nombres)):
            if nombres[i].lower() == nombre.lower():
                pos = i

        if pos == -1:
            print("La mascota no está registrada.")
        else:
            print("Antes -> Mascota:", nombres[pos], "| Responsable:", responsables[pos])
            nuevo = input("Nuevo responsable: ").strip()
            if nuevo == "":
                print("El responsable no puede estar vacío. No se hicieron cambios.")
            else:
                responsables[pos] = nuevo
                print("Después -> Mascota:", nombres[pos], "| Responsable:", responsables[pos])

    # ---------- 6. Cancelar cita ----------
    elif opcion == "6":
        hora = input("Hora de la cita a cancelar (8, 9, 10 u 11): ").strip()
        while hora not in horas_validas:
            hora = input("Hora no válida. Elige 8, 9, 10 u 11: ").strip()
        h = int(hora) - 8

        if cita_mascota[h] == "":
            print("Ese horario no tiene ninguna cita.")
        else:
            print("Antes -> Horario:", horarios[h], "| Estado: activa | Mascota:", cita_mascota[h],
                  "| Servicio:", cita_servicio[h])
            cita_mascota[h] = ""
            cita_servicio[h] = ""
            cita_adicional[h] = 0.0
            print("Después -> Horario:", horarios[h], "| Estado: libre")

    # ---------- 7. Resumen ----------
    elif opcion == "7":
        activas = 0
        total_estimado = 0
        horarios_activos = ""
        horarios_libres = ""
        cantidad = [0, 0, 0]

        for j in range(4):
            if cita_mascota[j] == "":
                horarios_libres = horarios_libres + horarios[j] + "  "
            else:
                activas = activas + 1
                horarios_activos = horarios_activos + horarios[j] + "  "
                for k in range(3):
                    if servicios[k] == cita_servicio[j]:
                        cantidad[k] = cantidad[k] + 1
                        total_estimado = total_estimado + precios[k] + cita_adicional[j]

        print("--- Resumen ---")
        print("Citas activas:", activas)
        print("Horarios con cita:", horarios_activos)
        print("Horarios libres:", horarios_libres)
        print("Total estimado:", total_estimado)
        print("Cantidad por servicio:")
        for k in range(3):
            print(" -", servicios[k], ":", cantidad[k])

    # ---------- 8. Salir ----------
    elif opcion == "8":
        print("Programa finalizado.")

    else:
        print("Opción no válida. Elige un número del 1 al 8.")
