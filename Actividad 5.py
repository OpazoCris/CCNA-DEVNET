import datetime
import random

# Información de la empresa
empresa = "CHARROS S.A - (Giro de la empresa venta de sándwiches y comida rápida)"
sucursal = "Santiago Centro, Chile"

print("==============================================")
print(f"Empresa: {empresa}")
print(f"Sucursal: {sucursal}")
print("==============================================\n")

# Listado de sándwiches y precios
sandwiches = {
    1: {"nombre": "Churrasco", "precio": 1500},
    2: {"nombre": "Completo", "precio": 1000},
    3: {"nombre": "Vegetariano", "precio": 2000},
    4: {"nombre": "Barros Luco", "precio": 3000},
}

# Mostrar catálogo
print("Listado de sándwiches disponibles:")
for clave, info in sandwiches.items():
    print(f"{clave}) {info['nombre']} - ${info['precio']}")
print("----------------------------------------------\n")

# Registrar cantidades
compra = {}
for clave, info in sandwiches.items():
    while True:
        try:
            cantidad = input(f"Ingrese la cantidad de {info['nombre']} (0 si no lleva): ")
            cantidad = int(cantidad)
            if cantidad < 0:
                print("*** Debe ingresar un número igual o mayor a 0.")
            else:
                compra[clave] = cantidad
                break
        except ValueError:
            print("*** Entrada inválida. Ingrese un número entero.")

# Código de descuento = RUT del cliente (opcional)
rut = input("Ingrese su RUT para descuento (o presione Enter si no tiene): ").strip()
codigo_usado = rut if rut != "" else "NO INGRESADO"

# Calcular subtotal y descuento
subtotal = sum(sandwiches[k]["precio"]*c for k,c in compra.items())
descuento = subtotal * 0.10 if rut != "" else 0
subtotal_con_descuento = subtotal - descuento

# Calcular IVA y total
iva = subtotal_con_descuento * 0.19
total = subtotal_con_descuento + iva

# Generar fecha/hora y código de boleta
fecha_hora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
boleta = f"BE{random.randint(1000,9999)}"

# Mostrar resumen completo
print("\n==============================================")
print("               RESUMEN DE COMPRA             ")
print("==============================================")
print(f"Empresa: {empresa}")
print(f"Sucursal: {sucursal}")
print(f"Boleta Nº: {boleta}")
print(f"Fecha/Hora: {fecha_hora}")
print("----------------------------------------------")
for clave, cantidad in compra.items():
    if cantidad > 0:
        nombre = sandwiches[clave]["nombre"]
        if cantidad > 1:
            nombre += "s"  # plural
        precio = sandwiches[clave]["precio"]
        total_item = precio * cantidad
        print(f"{nombre:15} x {cantidad:2} = ${total_item}")
print("----------------------------------------------")
print(f"Subtotal: ${subtotal}")
print(f"Código aplicado: {codigo_usado}")
if descuento > 0:
    print(f"Descuento 10%: -${descuento:.0f}")
print(f"IVA (19%): ${iva:.0f}")
print(f"TOTAL A PAGAR: ${total:.0f}")
print("==============================================")
print(f"       ¡Gracias por tu compra, ¡que lo disfrutes!")
print("==============================================")
