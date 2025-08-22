import random
from datetime import datetime
# Codigo de Cristopher Opazo Y Felipe Sobarzo

NOMBRE_EMPRESA = "CHARROS S.A - Artículos de Limpieza Sanitaria"
IVA = 19

PRODUCTOS = {
    1: {"nombre": "Mascarillas clínicas", "precio": 1000},
    2: {"nombre": "Guantes clínicos", "precio": 1000},
    3: {"nombre": "Delantal clínico", "precio": 2000},
    4: {"nombre": "Amonio Cuaternario", "precio": 3000}
}

def generar_numero_compra():
    return random.randint(100000, 999999)

def obtener_fecha_actual():
    return datetime.now().strftime("%d/%m/%Y %H:%M:%S")

def mostrar_encabezado():
    print("="*60)
    print(f"           {NOMBRE_EMPRESA}")
    print("="*60)

def mostrar_catalogo():
    print("\n📋 CATÁLOGO DE PRODUCTOS:")
    print("-" * 40)
    for codigo, producto in PRODUCTOS.items():
        print(f"{codigo}. {producto['nombre']:<25} CLP ${producto['precio']:,}")
    print("-" * 40)

def obtener_cantidad(nombre_producto):
    while True:
        try:
            cantidad = int(input(f"Cantidad de {nombre_producto}: "))
            if cantidad >= 0:
                return cantidad
            else:
                print("❌ Error: La cantidad debe ser un número positivo o cero")
        except ValueError:
            print("❌ Error: Debe ingresar un número entero válido")

def realizar_compra():
    carrito = {}
    
    print("\n🛒 SELECCIÓN DE PRODUCTOS")
    print("Ingrese la cantidad para cada producto (0 si no desea el producto):")
    print()
    
    for codigo, producto in PRODUCTOS.items():
        cantidad = obtener_cantidad(producto['nombre'])
        if cantidad > 0:
            carrito[codigo] = cantidad
    
    return carrito

def validar_rut(rut):
    rut = rut.strip().upper()
    
    if len(rut) != 10 or rut[8] != '-':
        return False
    
    cuerpo = rut[:8]
    dv = rut[9]
    
    if not cuerpo.isdigit():
        return False
    
    if not (dv.isdigit() or dv == 'K'):
        return False
    
    return True

def aplicar_descuento():
    print("\n🏷️  ¿Quiere utilizar su RUT para un 5% de descuento?")
    print("Formato requerido: XXXXXXXX-X (sin puntos, con guión)")
    respuesta = input("Presione Enter para continuar sin descuento o ingrese su RUT: ").strip()
    
    if respuesta == "":
        return 0, None
    elif validar_rut(respuesta):
        print(f"✅ RUT válido: 5% de descuento aplicado")
        return 5, respuesta.upper()
    else:
        print("❌ RUT no válido. Use el formato XXXXXXXX-X (8 dígitos, guión, dígito verificador)")
        print("Continuando sin descuento.")
        return 0, None

def calcular_totales(carrito, porcentaje_descuento):
    subtotal = 0
    
    for codigo, cantidad in carrito.items():
        precio_unitario = PRODUCTOS[codigo]['precio']
        subtotal += precio_unitario * cantidad
    
    descuento_monto = (subtotal * porcentaje_descuento) / 100
    subtotal_con_descuento = subtotal - descuento_monto
    iva_monto = (subtotal_con_descuento * IVA) / 100
    total_final = subtotal_con_descuento + iva_monto
    
    return {
        'subtotal': subtotal,
        'descuento_porcentaje': porcentaje_descuento,
        'descuento_monto': descuento_monto,
        'subtotal_con_descuento': subtotal_con_descuento,
        'iva_monto': iva_monto,
        'total_final': total_final
    }

def mostrar_factura(carrito, totales, codigo_descuento):
    numero_compra = generar_numero_compra()
    fecha_compra = obtener_fecha_actual()
    
    print("\n" + "="*60)
    print("                    FACTURA DE VENTA")
    print("="*60)
    print(f"Empresa: {NOMBRE_EMPRESA}")
    print(f"Número de Compra: {numero_compra}")
    print(f"Fecha: {fecha_compra}")
    print(f"IVA: {IVA}%")
    print("-" * 60)
    
    print("DETALLE DE PRODUCTOS:")
    print(f"{'Producto':<25} {'Cant.':<6} {'P.Unit.':<10} {'Total':<10}")
    print("-" * 60)
    
    for codigo, cantidad in carrito.items():
        producto = PRODUCTOS[codigo]
        precio_unitario = producto['precio']
        total_producto = precio_unitario * cantidad
        
        print(f"{producto['nombre']:<25} {cantidad:<6} CLP ${precio_unitario:,} CLP ${total_producto:,}")
    
    print("-" * 60)
    print(f"{'SUBTOTAL:':<45} CLP ${totales['subtotal']:,.0f}")
    
    if totales['descuento_porcentaje'] > 0:
        print(f"{'DESCUENTO (' + str(totales['descuento_porcentaje']) + '%):':<45} -CLP ${totales['descuento_monto']:,.0f}")
        if codigo_descuento:
            print(f"{'RUT usado: ' + codigo_descuento:<45}")
        print(f"{'SUBTOTAL CON DESCUENTO:':<45} CLP ${totales['subtotal_con_descuento']:,.0f}")
    
    print(f"{'IVA (' + str(IVA) + '%):':<45} CLP ${totales['iva_monto']:,.0f}")
    print("=" * 60)
    print(f"{'TOTAL A PAGAR:':<45} CLP ${totales['total_final']:,.0f}")
    print("=" * 60)

def confirmar_compra(carrito, totales, codigo_descuento):
    while True:
        print("\n🛒 RESUMEN DE LA COMPRA:")
        mostrar_factura(carrito, totales, codigo_descuento)
        
        opcion = input("\n¿Confirmar compra? (s/n) o 'e' para editar: ").lower().strip()
        
        if opcion in ['s', 'si', 'sí', 'y', 'yes']:
            return True, carrito
        elif opcion in ['n', 'no']:
            print("❌ Compra cancelada")
            return False, carrito
        elif opcion == 'e':
            print("\n📝 EDITAR COMPRA")
            carrito = realizar_compra()
            if not carrito:
                print("❌ No se seleccionaron productos")
                return False, carrito
            
            porcentaje_descuento, codigo_descuento = aplicar_descuento()
            totales = calcular_totales(carrito, porcentaje_descuento)
        else:
            print("❌ Opción no válida. Use 's' para confirmar, 'n' para cancelar, 'e' para editar")

def main():
    while True:
        try:
            mostrar_encabezado()
            mostrar_catalogo()
            
            carrito = realizar_compra()
            
            if not carrito:
                print("\n❌ No se seleccionaron productos")
                continuar = input("\n¿Desea realizar otra compra? (s/n): ").lower().strip()
                if continuar not in ['s', 'si', 'sí', 'y', 'yes']:
                    break
                continue
            
            porcentaje_descuento, codigo_descuento = aplicar_descuento()
            totales = calcular_totales(carrito, porcentaje_descuento)
            
            compra_confirmada, carrito_final = confirmar_compra(carrito, totales, codigo_descuento)
            
            if compra_confirmada:
                print("\n✅ ¡COMPRA REALIZADA CON ÉXITO!")
                print("Gracias por su preferencia")
            
            continuar = input("\n¿Desea realizar otra compra? (s/n): ").lower().strip()
            if continuar not in ['s', 'si', 'sí', 'y', 'yes']:
                print(f"\n✅ ¡Gracias por visitar {NOMBRE_EMPRESA}!")
                break
            
            print("\n" + "-"*80)
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Programa interrumpido por el usuario")
            break
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")
            continuar = input("¿Desea intentar nuevamente? (s/n): ").lower().strip()
            if continuar not in ['s', 'si', 'sí', 'y', 'yes']:
                break

if __name__ == "__main__":
    main()