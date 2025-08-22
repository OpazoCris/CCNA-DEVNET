import random
from datetime import datetime
# Codigo de Cristopher Opazo Y Felipe Sobarzo
NOMBRE_EMPRESA = "CHARROS S.A - Mascarillas lavables"
IVA = 19

PRODUCTOS = {
    1: {"nombre": "Mascarilla lavable básica", "precio": 500},
    2: {"nombre": "Mascarilla lavable premium", "precio": 800},
    3: {"nombre": "Pack 5 mascarillas básicas", "precio": 2200},
    4: {"nombre": "Pack 10 mascarillas premium", "precio": 7200}
}

COMUNAS_SANTIAGO = []  # Ya no se usa la lista, solo Santiago Centro es gratis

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
    print("-" * 50)
    for codigo, producto in PRODUCTOS.items():
        print(f"{codigo}. {producto['nombre']:<30} CLP ${producto['precio']:,}")
    print("-" * 50)
    print("💡 Envío gratis en compras sobre $15.000")
    print("🏠 Envío gratis en Santiago Centro, Región Metropolitana")
    print("📦 Comuna aledaña RM: $2,000 - Otra región: $3,000")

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

def obtener_direccion_envio():
    print("\n🚚 INFORMACIÓN DE ENVÍO")
    print("💡 Envío GRATIS en Santiago Centro, Región Metropolitana")
    print("📦 Comuna aledaña RM: $2,000")
    print("🌍 Otra región fuera de la RM: $3,000")
    print("-" * 50)
    
    comuna_destino = input("Ingrese la comuna de destino: ").strip().lower()
    direccion_completa = input("Ingrese la dirección completa: ").strip()
    
    # Verificar si es exactamente "santiago centro"
    if comuna_destino == "santiago centro":
        tipo_envio = "Santiago Centro, RM"
        costo_envio = 0
        descripcion = "Gratis (Santiago Centro, RM)"
        print(f"\n✅ Envío GRATIS a Santiago Centro")
    else:
        print(f"\n📍 Comuna ingresada: '{comuna_destino.title()}'")
        print("Seleccione el tipo de envío:")
        print("1. Comuna aledaña en Región Metropolitana ($2,000)")
        print("2. Comuna en otra región fuera de la RM ($3,000)")
        
        while True:
            try:
                opcion = int(input("Seleccione opción (1 o 2): "))
                if opcion == 1:
                    tipo_envio = "Comuna aledaña RM"
                    costo_envio = 2000
                    descripcion = "Comuna aledaña RM ($2,000)"
                    break
                elif opcion == 2:
                    tipo_envio = "Otra región fuera RM"
                    costo_envio = 3000
                    descripcion = "Otra región fuera RM ($3,000)"
                    break
                else:
                    print("❌ Opción inválida. Seleccione 1 o 2")
            except ValueError:
                print("❌ Error: Ingrese un número válido")
    
    return {
        'comuna': comuna_destino.title(),
        'direccion': direccion_completa,
        'tipo': tipo_envio,
        'costo': costo_envio,
        'descripcion': descripcion
    }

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

def calcular_totales(carrito, porcentaje_descuento, info_envio):
    subtotal = 0
    
    for codigo, cantidad in carrito.items():
        precio_unitario = PRODUCTOS[codigo]['precio']
        subtotal += precio_unitario * cantidad
    
    # Aplicar descuento solo al subtotal de productos
    descuento_monto = (subtotal * porcentaje_descuento) / 100
    subtotal_con_descuento = subtotal - descuento_monto
    
    # Determinar costo de envío
    costo_envio = info_envio['costo']
    
    # Si el subtotal (con descuento) es >= 15000, envío gratis
    if subtotal_con_descuento >= 15000:
        costo_envio = 0
        info_envio['descripcion'] = "Gratis (compra sobre $15,000)"
        info_envio['costo'] = 0
    
    # Calcular IVA sobre subtotal con descuento + envío
    base_iva = subtotal_con_descuento + costo_envio
    iva_monto = (base_iva * IVA) / 100
    total_final = base_iva + iva_monto
    
    return {
        'subtotal': subtotal,
        'descuento_porcentaje': porcentaje_descuento,
        'descuento_monto': descuento_monto,
        'subtotal_con_descuento': subtotal_con_descuento,
        'costo_envio': costo_envio,
        'base_iva': base_iva,
        'iva_monto': iva_monto,
        'total_final': total_final
    }

def mostrar_factura(carrito, totales, codigo_descuento, info_envio):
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
    
    # Información de envío
    print("INFORMACIÓN DE ENVÍO:")
    print(f"Comuna: {info_envio['comuna']}")
    print(f"Dirección: {info_envio['direccion']}")
    print(f"Tipo: {info_envio['descripcion']}")
    print("-" * 60)
    
    print("DETALLE DE PRODUCTOS:")
    print(f"{'Producto':<30} {'Cant.':<6} {'P.Unit.':<10} {'Total':<10}")
    print("-" * 60)
    
    for codigo, cantidad in carrito.items():
        producto = PRODUCTOS[codigo]
        precio_unitario = producto['precio']
        total_producto = precio_unitario * cantidad
        
        print(f"{producto['nombre']:<30} {cantidad:<6} CLP ${precio_unitario:,} CLP ${total_producto:,}")
    
    print("-" * 60)
    print(f"{'SUBTOTAL PRODUCTOS:':<45} CLP ${totales['subtotal']:,.0f}")
    
    if totales['descuento_porcentaje'] > 0:
        print(f"{'DESCUENTO (' + str(totales['descuento_porcentaje']) + '%):':<45} -CLP ${totales['descuento_monto']:,.0f}")
        if codigo_descuento:
            print(f"{'RUT usado: ' + codigo_descuento:<45}")
        print(f"{'SUBTOTAL CON DESCUENTO:':<45} CLP ${totales['subtotal_con_descuento']:,.0f}")
    
    print(f"{'COSTO DE ENVÍO:':<45} CLP ${totales['costo_envio']:,.0f}")
    print(f"{'SUBTOTAL + ENVÍO:':<45} CLP ${totales['base_iva']:,.0f}")
    print(f"{'IVA (' + str(IVA) + '%):':<45} CLP ${totales['iva_monto']:,.0f}")
    print("=" * 60)
    print(f"{'TOTAL A PAGAR:':<45} CLP ${totales['total_final']:,.0f}")
    print("=" * 60)

def confirmar_compra(carrito, totales, codigo_descuento, info_envio):
    while True:
        print("\n🛒 RESUMEN DE LA COMPRA:")
        mostrar_factura(carrito, totales, codigo_descuento, info_envio)
        
        opcion = input("\n¿Confirmar compra? (s/n) o 'e' para editar: ").lower().strip()
        
        if opcion in ['s', 'si', 'sí', 'y', 'yes']:
            return True, carrito, info_envio
        elif opcion in ['n', 'no']:
            print("❌ Compra cancelada")
            return False, carrito, info_envio
        elif opcion == 'e':
            print("\n📝 EDITAR COMPRA")
            carrito = realizar_compra()
            if not carrito:
                print("❌ No se seleccionaron productos")
                return False, carrito, info_envio
            
            info_envio = obtener_direccion_envio()
            porcentaje_descuento, codigo_descuento = aplicar_descuento()
            totales = calcular_totales(carrito, porcentaje_descuento, info_envio)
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
            
            info_envio = obtener_direccion_envio()
            porcentaje_descuento, codigo_descuento = aplicar_descuento()
            totales = calcular_totales(carrito, porcentaje_descuento, info_envio)
            
            compra_confirmada, carrito_final, info_envio_final = confirmar_compra(
                carrito, totales, codigo_descuento, info_envio)
            
            if compra_confirmada:
                print("\n✅ ¡COMPRA REALIZADA CON ÉXITO!")
                print("📦 Su pedido será enviado en 1-3 días hábiles")
                print("😷 Gracias por proteger tu salud y la de tu familia")
            
            continuar = input("\n¿Desea realizar otra compra? (s/n): ").lower().strip()
            if continuar not in ['s', 'si', 'sí', 'y', 'yes']:
                print(f"\n✅ ¡Gracias por visitar {NOMBRE_EMPRESA}!")
                print("🔒 Mantente seguro, mantente protegido")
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