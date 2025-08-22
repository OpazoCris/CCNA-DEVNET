print("==============================================")
print("     CONCURSO: TABLA DE MULTIPLICAR          ")
print("==============================================\n")

while True:
    # Entrada y validación
    numero = int(input("Ingrese un número positivo: "))
    if numero <= 0:
        print("*** Debe ingresar un número POSITIVO. Intente de nuevo.\n")
        continue

    # Mostrar tabla de multiplicar
    print("\n==============================================")
    print(f"        TABLA DE MULTIPLICAR DEL {numero}       ")
    print("==============================================")
    for i in range(1, 11):
        print(f"{numero} x {i:2} = {numero * i}")
    print("==============================================\n")

    # Preguntar si desea intentarlo otra vez
    otra_vez = input("¿Desea generar otra tabla? (s/n): ").lower()
    if otra_vez != "s":
        print("\n==============================================")
        print("     Gracias por participar.   ")
        print("==============================================")
        break
