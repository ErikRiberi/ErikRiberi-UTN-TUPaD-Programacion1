
print("\n Ejercicio 1 - “Caja del Kiosco” \n")


nombre_cliente = (input ("Cliente: "))

# Verificación de que la variable nombre_cliente contenga solo letras
while (nombre_cliente.isalpha() == False) :
    nombre_cliente = (input ("Reingrese su nombre (solo letras son aceptadas): "))

cantidad_productos = (input("Cantidad de productos comprados: "))

# Verificación de que cantidad_productos sea número y que en caso de serlo, también sea distinto de 0
while (not (cantidad_productos.isdigit()) or ((cantidad_productos.isdigit() ) and (int(cantidad_productos) == 0))) :
    cantidad_productos = input ( "Reingrese la cantidad (solo números enteros positivos aceptados): ")

cantidad_productos = int(cantidad_productos)
sin_descuentos = 0
con_descuentos = 0

for i in range (cantidad_productos) :
    
    precio = (input(f"Ingrese el precio de su producto n°{(i+1)}: "))

    # Valida que precio sea entero positivo
    while (not (precio.isdigit()) or ((precio.isdigit() ) and (int(precio) == 0))) :
        precio = input ( "Reingrese su precio (solo números enteros positivos aceptados): ")

    descuento = (input( "Tiene descuento? (s/n): "))
    
    # Valida que descuento sea "s", "S", "n" o "N"
    while (descuento.isalpha() == False) or (( descuento.upper() != "S" ) and ( descuento.upper() != "N")): 
        descuento = input ( "Reingrese para verificar descuento (solo las letras S y N son aceptadas): ")

    precio = int(precio)
    precio_descuento = precio

    # Cálculo descuento en caso de que exista   
    if (descuento.upper() == "S") : 
        precio_descuento = precio*0.9

    sin_descuentos += precio
    con_descuentos += precio_descuento

ahorro = sin_descuentos - con_descuentos
promedio = (con_descuentos/(cantidad_productos))

print(f"\nTotal sin descuentos: ${sin_descuentos:.2f} ")
print(f"Total con descuentos: ${con_descuentos:.2f} ")
print(f"Ahorro total: ${ahorro:.2f} ") 
print(f"Promedio por producto: ${promedio:.2f} \n" )



        