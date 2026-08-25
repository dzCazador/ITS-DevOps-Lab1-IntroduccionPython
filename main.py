# Ejercicio 1
print("===== Ejercicio 1 =====")
# Declaración de variables
nombre = "Cristian"
edad = 48
ciudad = "San Patricio del Chañar"
altura = 1.70

# Mostrar datos por pantalla
print("Nombre:", nombre)
print("Edad:", edad)
print("Ciudad:", ciudad)
print("Altura:", altura)

print("--- Tipos de datos ---")
print("Tipo de 'nombre':", type(nombre))
print("Tipo de 'edad':", type(edad))
print("Tipo de 'ciudad':", type(ciudad))
print("Tipo de 'altura':", type(altura))

# Ejercicio 2
print("\n===== Ejercicio 2 =====")
# Lectura de datos desde teclado
nombre_ingresado = input("Ingrese su nombre: ")
edad_ingresada = int(input("Ingrese su edad: "))
altura_ingresada = float(input("Ingrese su altura: "))

# Mostrar datos y sus tipos
print("\n--- Datos ingresados ---")
print(f"Nombre: {nombre_ingresado} | Tipo: {type(nombre_ingresado)}")
print(f"Edad: {edad_ingresada} | Tipo: {type(edad_ingresada)}")
print(f"Altura: {altura_ingresada} | Tipo: {type(altura_ingresada)}")
