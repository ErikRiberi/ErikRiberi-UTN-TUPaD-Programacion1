
print("\n Ejercicio 4  — “Escape Room: La Bóveda” \n")


# Variables iniciales 
energia = 100 
tiempo = 12 
cerraduras_abiertas = 0 
alarma = False 
traba = 0
validador = 0
codigo_parcial = "" 
proceso = 0

nombre_agente = (input ("Nombre de agente: "))

# Verificación de nombre_operador como string
while (nombre_agente.isalpha() == False) :
    nombre_agente = (input ("Reingrese el nombre (solo letras son aceptadas): "))

print("\n ----- Menú de acciones ----- ")

while (energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma == True and tiempo < 3)):

    print(f"\n--- ESTADO DEL AGENTE: {nombre_agente} ---")
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    print(f"Alarma: {'ACTIVADA' if alarma else 'DESACTIVADA'} | Código: {codigo_parcial}")
    print("1. Forzar cerradura (costo: -20 energía, -2 tiempo) ")
    print("2. Hackear panel (costo: -10 energía, -3 tiempo)")
    print("3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)")
    
    opcion = input( "\nOpción: ")

    # Verificación de caracter ingresado
    if (opcion.isdigit()):
        opcion = int(opcion)

        # Verificación de peretenencia del caracter ingresado al rango de valores permitidos
        if (opcion < 4) and (opcion > 0):
            
            
            #Opciones y respuestas
            if opcion == 1:

                energia -= 20
                tiempo -= 2
                traba += 1

                # Energía baja y riesgo de alarma
                if energia < 40:
                    print ("Su energía es baja, riesgo de alarma: ")       
                    validador = input("Ingrese un n° para validar (1, 2, o 3): ")
                    while  (validador != "1" and validador != "2" and validador != "3"):
                        validador = input( "Error: ingrese un número válido (1, 2, o 3): ")
                    if validador == "3":
                        alarma = True
                        print("\nEntrada incorrecta, ALARMA ACTIVADA")

                elif traba == 3: # regla anti-spam
                    alarma = True
                    print("\nDemasiados intentos sucesivos, ALARMA ACTIVADA")
                
                if not alarma:
                    cerraduras_abiertas += 1
                    print("\n¡Lograste abrir una cerradura más!")
            
            elif opcion == 2:

                traba = 0
                energia -= 10
                tiempo -= 3
                print("\n-----HACKEANDO SISTEMA-----")

                # Cargando y validando código
                for i in range (1,5):
                    if len(codigo_parcial) >= 4:
                        proceso = i + 4
                    else: 
                        proceso = i    
                    codigo_parcial += "*"
                    print(f"Proceso {proceso}/8 ")# detalle en pantalla

                if len(codigo_parcial) >= 8:
                    cerraduras_abiertas += 1
                    print(codigo_parcial)
                    print("\nHackeo terminado ¡Lograste abrir una cerradura más! ")
                    codigo_parcial = ""
                    proceso = 0
                else:
                    print("\nHackeo no terminado")

            elif opcion == 3:

                traba = 0
                tiempo -= 1
                if alarma:
                    energia -= 10 # penalización por alarma
                if energia <= 85: # máximo de energía = 100
                    energia += 15
                else:
                    energia = 100
        else:
            print( "\nError: opción fuera de rango.")
    else:
        print( "\nError: ingrese un número válido.")

if alarma and tiempo <= 3 and cerraduras_abiertas != 3:
    print("\nDERROTA Su misión a fallado, SISTEMA BLOQUEADO") 
elif cerraduras_abiertas == 3 :
    print("\nVICTORIA, ha logrado abrir la bóveda")
elif energia <= 0 or tiempo <= 0 :
    print("\nDERROTA se ha quedado sin energía o tiempo")

print("")