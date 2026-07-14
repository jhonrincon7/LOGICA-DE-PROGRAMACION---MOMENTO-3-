import csv

Asistentes = []
Entradas_Maximas = 20

while True:

    print("\n---MUNDIAL 2026---")
    print("1.--REGISTRAR---")
    print("2.--VER LISTA---")
    print("3.--EDITAR NOOMBRE---")
    print("4.--QUITAR PERSONAS---")
    print("5.--ESTADISTICAS---")
    print("6.--GENERAR REPORTE CSV---")
    print("7.--SALIR---")

    try:
        opcion = int(input("SELECCIONA UNA OPCION: "))

    except ValueError:
        print("INGRESE SOLO NUMEROS")
        continue

    if opcion == 1:

        if len(Asistentes) >= Entradas_Maximas:
            print("SIN ENTRADAS")

        else:
            nombre = input("NOMBRE DEL ASISTENTE")

            if nombre == "":
                print("NO SE PUEDE DEJAR ESPACIOS VACIOS")

            elif nombre.isdigit():
                print("INGRESA UN NOMBRE VALIDO")

            elif nombre in Asistentes:
                print("ASISTENTE YA REGISTRADO")

            else:
                Asistentes.append(nombre)
                print("ASISTENTE REGISTRADO")


    elif opcion == 2:

        if len(Asistentes) == 0:
            print("NO HAY PERSONAS REGISTRADAS")

        else:
            print("\n---LISTA DE ASISTENTES---")

            for i in range(len(Asistentes)):
                print(i + 1, "-", Asistentes[i])

    elif opcion == 3:

        if len(Asistentes) == 0:
            print("NO HAY PERSONAS REGISTRADAS")

        else:
            nombre_listado = input("NOMBRE A CORREGIR")

            if nombre_listado in Asistentes:

                nuevo_nombre = input("NUEVO NOMBRE")

                if nuevo_nombre == "":
                    print("NO PUEDE DEJAR ESPACIOS VACIOS")

                elif nuevo_nombre.isdigit():
                    print("INGRESE NOMBRE VALIDO")

                elif nuevo_nombre in Asistentes:
                    print("NOMBRE YA EXISTENTE")

                else:

                    for i in range(len(Asistentes)):

                        if Asistentes[i] == nombre_listado:
                            Asistentes[i] = nuevo_nombre

                    print("NOMBRE ACTUALIZADO")

            else:
                print("EL NOMBRE NO SE ENCUENTRA")

    elif opcion == 4:

        if len(Asistentes) == 0:
            print("NO HAY PERSONAS REGISTRADAS")

        else:
            elimina_nombre = input("INGRESE EL NOMBRE")

            if elimina_nombre in Asistentes:
                Asistentes.remove(elimina_nombre)
                print("ASISTENTE ELIMINADO")

            else:
                print("EL NOMBRE NO ESTA EN LISTA")

    elif opcion == 5:

        print("\n---ESTADISTICAS---")
        print("CANTIDAD DE ASISTENTES", len(Asistentes))
        print("ENTRADAS DISPONIBLES", Entradas_Maximas - len(Asistentes))
        print("MAXIMO DE ASISTENTES", Entradas_Maximas)

    elif opcion == 6:

        if len(Asistentes) == 0:
            print("NO HAY ASISTENTES PARA UN REPORTE")

        else:

            with open("Reporte_Asistentes.csv", mode="w", newline="", encoding="utf-8") as archivo:

                escritor = csv.writer(archivo)

                escritor.writerow(["Numero", "Nombre"])

                for i in range(len(Asistentes)):
                    escritor.writerow([i + 1, Asistentes[i]])

            print("REPORTE GENERADO")
            print("ARCHIVO GUARDADO COMO Reporte_Asistentes.csv")

    elif opcion == 7:

        print("PROGRAMA TERMINADO")
        break

    else:
        print("OPCION NO VALIDA")