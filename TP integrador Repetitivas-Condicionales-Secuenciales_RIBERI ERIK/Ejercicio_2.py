
print("\n Ejercicio 2 - “Acceso al Campus y Menú Seguro” \n")

# Variable validadoras
usuario_correcto = "alumno" 
clave_correcta = "python123"


intento = 1
usuario = ""
clave = ""

# Ingreso y verificación de datos
while (intento < 4) and (usuario != usuario_correcto) and (clave != clave_correcta):

    usuario = input( f"Intento {intento}/3 - Usuario: ")
    clave = input( "Clave: ")

    if (usuario != usuario_correcto) or (clave != clave_correcta): 
        print ( "Error: Credenciales inválidas\n")

    intento +=1

if intento == 4:
    print( "Cuenta bloqueada\n")
    opcion = 4
else :
    print( "Acceso concedido.\n")
    opcion = 0


# Menú selector
while (opcion != 4):

    print( "1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
    opcion = input( "Opción: ")

    # Verificación de caracter ingresado
    if (opcion.isdigit()):

        opcion = int(opcion)

        # Verificación de peretenencia del caracter ingresado al rango de valores permitidos
        if (opcion < 5) and (opcion > 0):

            #Opciones y respuestas
            if opcion == 1:
                print ( "Inscripto\n")

            elif opcion == 2:
                clave = input( "Nueva clave: ")

                # Verificación de longitud de nueva clave
                while len(clave) < 6:
                    print( "Error: mínimo 6 caracteres.")
                    clave = input( "Nueva clave: ")
                clave_prueba = input( "Reingrese nueva clave: ")

                # Verificación de coincidencia de nueva clave
                if clave == clave_prueba:
                    print( "Clave cambiada con éxito. \n")
                else:
                    print( "Las claves ingresadas no coinciden. \n")
            
            elif opcion == 3:
                print( "Recuerda, hecho es mejor que perfecto. \n")
            
        else:
            print( "Error: opción fuera de rango.\n")

    else:
        print( "Error: ingrese un número válido.\n")

print("")





