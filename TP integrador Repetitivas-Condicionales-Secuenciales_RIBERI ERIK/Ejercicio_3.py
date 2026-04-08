
print("\n Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”\n")


lunes_1 = "libre"
lunes_2 = "libre"
lunes_3 = "libre"
lunes_4 = "libre"

martes_1 = "libre"
martes_2 = "libre"
martes_3 = "libre"

nombre_operador = (input ("Nombre de operador: "))

# Verificación de nombre_operador como string
while (nombre_operador.isalpha() == False) :
    nombre_operador = (input ("Reingrese su nombre (solo letras son aceptadas): "))


opcion = 0

# Menú selector
while (opcion != 5):

    print( f"\n ----- Agenda de {nombre_operador} ----- ")
    print( "1. Reservar turno")
    print( "2. Cancelar turno (por nombre) ")
    print( "3. Ver agenda del día ")
    print( "4. Ver resumen general")
    print( "5. Cerrar sistema")

    opcion = input( "\nOpción: ")

    # Verificación de caracter ingresado
    if (opcion.isdigit()):
        opcion = int(opcion)

        # Verificación de peretenencia del caracter ingresado al rango de valores permitidos
        if (opcion < 6) and (opcion > 0):

            #Opciones y respuestas
            if opcion == 1:
                día = 0  

                while (día != 1) and (día != 2):
                    print ( "\nQue día quiere reservar turno: ")
                    print (" 1 = Lunes")
                    print (" 2 = Martes")
                    día = input ("\n Día: ")
                    
                    if (día.isdigit() and (int(día) == 1 or int(día) == 2)):
                        día = int(día)

                        nombre_paciente = (input ("\nIngrese nombre: "))

                        while (nombre_paciente.isalpha() == False) :
                            nombre_paciente = (input ("Reingrese el nombre (solo letras son aceptadas): "))
                        

                        if día == 1:

                            # Chequeo de existencia de turno con el nombre ingresado para día lunes
                            if (lunes_1 == nombre_paciente) or (lunes_2 == nombre_paciente) or (lunes_3 == nombre_paciente) or (lunes_4 == nombre_paciente):
                                print ("\nYa hay un turno el día lunes cargado a ese nombre")

                            elif lunes_1 == "libre":
                                lunes_1 = nombre_paciente
                                print("\nTurno agendado para el día lunes")
                                
                            elif lunes_2 == "libre":
                                lunes_2 = nombre_paciente
                                print("\nTurno agendado para el día lunes")

                            elif lunes_3 == "libre":
                                lunes_3 = nombre_paciente
                                print("\nTurno agendado para el día lunes")

                            elif lunes_4 == "libre":
                                lunes_4 = nombre_paciente
                                print("\nTurno agendado para el día lunes")

                            else:
                                print ("\nNo hay turnos disponibles para el día lunes")

                        else :  
                            
                            # Chequeo de existencia de turno con el nombre ingresado para día martes
                            if (martes_1 == nombre_paciente) or (martes_2 == nombre_paciente) or (martes_3 == nombre_paciente):
                                print ("\nYa hay un turno el día martes cargado a ese nombre")

                            elif martes_1 == "libre":
                                martes_1 = nombre_paciente
                                print("\nTurno agendado para el día martes")

                            elif martes_2 == "libre":
                                martes_2 = nombre_paciente
                                print("\nTurno agendado para el día martes")

                            elif martes_3 == "libre":
                                martes_3 = nombre_paciente
                                print("\nTurno agendado para el día martes")
                            
                            else:
                                print ("\nNo hay turnos disponibles para el día martes")

                    else :  
                        print("\nError: ingrese un número válido.")          

            elif opcion == 2:
                día = 0  

                while (día != 1) and (día != 2):
                    print ( "\nQue día quiere cancelar el turno: ")
                    print (" 1 = Lunes")
                    print (" 2 = Martes")
                    día = input ("\n Día: ")
                    
                    if (día.isdigit() and (int(día) == 1 or int(día) == 2)):
                        día = int(día)

                        nombre_paciente = (input ("\nIngrese nombre: "))

                        while (nombre_paciente.isalpha() == False) :
                            nombre_paciente = (input ("Reingrese el nombre (solo letras son aceptadas): "))

                        if día == 1:

                            # Chequeo de existencia de turno para el nombre del paciente en el día lunes
                            if (lunes_1 != nombre_paciente) and (lunes_2 != nombre_paciente) and (lunes_3 != nombre_paciente) and (lunes_4 != nombre_paciente):
                                print ("\nNo hay turnos agendados para el día lunes a ese nombre")

                            elif lunes_1 == nombre_paciente:
                                lunes_1 = "libre"
                                print("\nTurno del día lunes cancelado")
                                
                            elif lunes_2 == nombre_paciente:
                                lunes_2 = "libre"
                                print("\nTurno del día lunes cancelado")

                            elif lunes_3 == nombre_paciente:
                                lunes_3 = "libre"
                                print("\nTurno del día lunes cancelado")

                            elif lunes_4 == nombre_paciente:
                                lunes_4 = "libre"
                                print("\nTurno del día lunes cancelado")
                            

                        else :  

                            # Chequeo de existencia de turno para el nombre del paciente en el día martes
                            if (martes_1 != nombre_paciente) and (martes_2 != nombre_paciente) and (martes_3 != nombre_paciente):
                                print (f"\nNo hay turnos agendados para el día martes a ese nombre")

                            elif martes_1 == nombre_paciente:
                                martes_1 = "libre"
                                print("\nTurno del día martes cancelado")
                                
                            elif martes_2 == nombre_paciente:
                                martes_2 = "libre"
                                print("\nTurno del día martes cancelado")

                            elif martes_3 == nombre_paciente:
                                martes_3 = "libre"
                                print("\nTurno del día martes cancelado")

                    else :  
                        print( "Error: ingrese un número válido.")          

            elif opcion == 3:
                día = 0  

                while (día != 1) and (día != 2):
                    print ( "\nDe que día desea ver agenda: ")
                    print (" 1 = Lunes")
                    print (" 2 = Martes")
                    día = input ("\n Día: ")
                    
                    if (día.isdigit() and (int(día) == 1 or int(día) == 2)):
                        día = int(día)

                        if día == 1:
                            print(" \nLos turnos del día lunes son: ")
                            print(f" Turno 1: {lunes_1}")
                            print(f" Turno 2: {lunes_2}")
                            print(f" Turno 3: {lunes_3}")
                            print(f" Turno 4: {lunes_4}")

                        else:
                            print(" \nLos turnos del día martes son: ")
                            print(f" Turno 1: {martes_1}")
                            print(f" Turno 2: {martes_2}")
                            print(f" Turno 3: {martes_3}")


                    else :  
                        print("\nError: ingrese un número válido.")  

            elif opcion == 4:

                # Cálculos de condiciones de días
                # Lunes
                disponibles_lunes = 4

                if lunes_1 != "libre":
                    disponibles_lunes -= 1
                if lunes_2 != "libre":
                    disponibles_lunes -= 1
                if lunes_3 != "libre":
                    disponibles_lunes -= 1
                if lunes_4 != "libre":
                    disponibles_lunes -= 1
                
                ocupados_lunes = 4 - disponibles_lunes

                # Martes
                disponibles_martes = 3

                if martes_1 != "libre":
                    disponibles_martes -= 1
                if martes_2 != "libre":
                    disponibles_martes -= 1
                if martes_3 != "libre":
                    disponibles_martes -= 1

                ocupados_martes = 3 - disponibles_martes

                # Día con mas turnos
                if ocupados_lunes > ocupados_martes:
                    dia_masocupado = "lunes"
                elif ocupados_martes > ocupados_lunes:
                    dia_masocupado = "martes"
                else:
                    dia_masocupado = "tanto lunes como martes tienen igual cantidad de turnos. "
                

                print("Resumen general: \n")
                print(" Lunes")
                print(f"Turnos disponibles: {disponibles_lunes}")
                print(f"Turnos ocupados: {ocupados_lunes}\n")

                print(" Martes")
                print(f"Turnos disponibles: {disponibles_martes}")
                print(f"Turnos ocupados: {ocupados_martes}\n")

                print(f"Día con mas turnos: {dia_masocupado}")

            else:
                print("")            
        else:
            print( "Error: opción fuera de rango.")

    else:
        print( "Error: ingrese un número válido.")









