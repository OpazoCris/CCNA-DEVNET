import datetime
import random

print("==============================================")
print("           ENCUESTA CHARROS S.A              ")
print("==============================================\n")

# Registrar fecha y hora
fecha_hora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")

# Registrar datos de la persona
nombre = input("Ingrese su nombre: ")
while True:
    try:
        edad = int(input("Ingrese su edad: "))
        if edad <= 0:
            print("*** Debe ingresar una edad válida.")
        else:
            break
    except ValueError:
        print("*** Debe ingresar un número entero para la edad.")

genero = input("Ingrese su género (M/F): ").strip().upper()

# Número de celular válido en Chile: 9 dígitos, empieza con 9
while True:
    celular = input("Ingrese su número de celular (9 dígitos, empieza con 9): ").strip()
    if celular.isdigit() and len(celular) == 9 and celular.startswith("9"):
        break
    else:
        print("*** Número inválido. Debe tener 9 dígitos y comenzar con 9.")

# Generar comprobante de ingreso
comprobante = f"EN{random.randint(1000,9999)}"

# Mostrar resultado según género
print("\n==============================================")
print("              DETALLE DE ENCUESTA            ")
print("==============================================")
print(f"Comprobante: {comprobante}")
print(f"Fecha/Hora : {fecha_hora}")
print("----------------------------------------------")

if genero == "M":
    print("Género: VARÓN")
    print(f"Nombre : {nombre}")
    print(f"Edad   : {edad}")
    print(f"Celular: {celular}")
elif genero == "F":
    print("Género: MUJER")
    print(f"Nombre : {nombre}")
    print(f"Celular: {celular}")
else:
    print("Género ingresado no válido. Use 'M' para varón o 'F' para mujer.")

print("==============================================")
print("🎉 POR PARTICIPAR, LLEVATE UN DESCUENTO DICTANDO SU RUT EN TIENDAS CHARROS S.A! 🎉")
print("==============================================")
