
print("\n Ejercicio 5  — “Escape Room: La Arena del Gladiador” \n")


# Variables iniciales 
HP_gladiador = 100
HP_enemigo = 100   
pociones = 3   
daño_base_g = 15   
daño_base_e = 12 


print(" --- BIENVENIDO A LA ARENA --- ")
nombre_gladiador = (input ("\nNombre del Gladiador: "))

# Verificación de nombre_operador como string
while (nombre_gladiador.isalpha() == False) :
    nombre_gladiador = (input ("Solo se permiten letras: "))

print("\n == INICIO DEL COMBATE == ")

while (HP_gladiador > 0 and HP_enemigo > 0):

    print(f"{nombre_gladiador} (HP: {HP_gladiador}) vs Enemigo (HP: {HP_enemigo}) | Pociones: {pociones}")
    print("1. Ataque pesado ")
    print("2. Ráfaga veloz")
    print("3. Curar")
    
    opcion = input( "Opción: ")

    # Verificación de caracter ingresado
    if (opcion.isdigit()):
        opcion = int(opcion)

        # Verificación de peretenencia del caracter ingresado al rango de valores permitidos
        if (opcion < 4) and (opcion > 0):
            
            # Turno Gladiador
            # Opciones y respuestas
            if opcion == 1:

                if HP_enemigo < 20:    
                    HP_enemigo = (HP_enemigo - float(daño_base_g)* 1.5 )
                    print(f"Golpe Crítico ¡Atacaste al enemigo por {22.5} puntos de daño!")
                else:
                    print(f"¡Atacaste al enemigo por {daño_base_g} puntos de daño!")
                    HP_enemigo = HP_enemigo - 15


            elif opcion == 2:
                print(">> ¡Inicias una ráfaga de golpes!")
                for i in range (1,4):
                    print("> Golpe conectado por 5 de daño...")
                    HP_enemigo -= 5

            elif opcion == 3:
                 if pociones > 0:
                      HP_gladiador += 30
                      pociones -= 1
                 else:
                      print("¡No quedan pociones! Pierdes tu turno")
            
            # Turno enemigo
            print("¡El enemigo te atacó por 12 puntos de daño!")
            HP_gladiador -= 12


            if (HP_gladiador > 0 and HP_enemigo > 0):
                print("\n== NUEVO TURNO ===")
            
        else:
            print( "Error: opción fuera de rango.")
    else:
        print( "Error: ingrese un número válido.")


# Mensaje final
if HP_gladiador > 0:
    print(f"¡VICTORIA! {nombre_gladiador}  ha ganado la batalla. ") 
else:
    print(f" DERROTA. Has caído en combate.")

print("")