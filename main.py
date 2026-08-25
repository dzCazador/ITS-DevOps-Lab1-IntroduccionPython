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

# Ejercicio 3
print("\n===== Ejercicio 3 =====")
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))

print(f"Suma: {num1 + num2}")
print(f"Resta: {num1 - num2}")
print(f"Multiplicación: {num1 * num2}")

if num2 != 0:
    print(f"División: {num1 / num2}")
    print(f"Resto de la división: {num1 % num2}")
else:
    print("No se puede dividir por cero.")

# Ejercicio 4
print("\n===== Ejercicio 4 =====")
edad = int(input("Ingrese su edad: "))

if edad >= 18:
    print("Es mayor de edad.")
else:
    print("Es menor de edad.")

# Ejercicio 5
print("\n===== Ejercicio 5 =====")
numero = float(input("Ingrese un número: "))

if numero > 0:
    print("El número es positivo.")
elif numero < 0:
    print("El número es negativo.")
else:
    print("El número es cero.")    

# Ejercicio 6
print("\n===== Ejercicio 6 =====")
numeros = [10, 25, 8, 40, 15, 30]

print("1. Lista completa:", numeros)
print("2. Primer elemento:", numeros[0])
print("3. Último elemento:", numeros[-1])
print("4. Cantidad de elementos:", len(numeros))    

# Ejercicio 7
print("\n===== Ejercicio 7 =====")
nombres = ["Ana", "Pedro", "Laura", "Juan", "Sofía"]

for nombre in nombres:
    print(nombre)

# Ejercicio 8
print("\n===== Ejercicio 8 =====")
notas = [8, 4, 6, 10, 3, 7, 5]

for nota in notas:
    if nota >= 6:
        print(f"Nota: {nota} - Aprobado")
    else:
        print(f"Nota: {nota} - Desaprobado")

# Ejercicio 9
print("\n===== Ejercicio 9 =====")
limite = int(input("Ingrese un número: "))

for i in range(1, limite + 1):
    print(i)        

# Ejercicio 10
print("\n===== Ejercicio 10 =====")
alumnos = ["Ana", "Pedro", "Laura", "Juan"]
notas = [8, 5, 9, 4]

for i in range(len(alumnos)):
    nombre = alumnos[i]
    nota = notas[i]

    if nota >= 6:
        estado = "Aprobado"
    else:
        estado = "Desaprobado"

    print(f"{nombre} - {nota} - {estado}")    