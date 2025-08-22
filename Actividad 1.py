# Codigo de Cristopher Opazo Y Felipe Sobarzo

def obtener_numero(posicion):
    numeros_texto = ["primer", "segundo", "tercer"]
    
    while True:
        try:
            numero = int(input(f"Ingrese el {numeros_texto[posicion-1]} número: "))
            return numero
        except ValueError:
            print(" Error: Debe ingresar un número entero válido")

def comparar_numeros(a, b, c):
    if a >= b and a >= c:
        return a, "primero"
    elif b >= a and b >= c:
        return b, "segundo"
    else:
        return c, "tercero"

def verificar_empates(a, b, c, mayor):
    numeros = [a, b, c]
    posiciones = ["primero", "segundo", "tercero"]
    
    if numeros.count(mayor) > 1:
        empatados = []
        for i, num in enumerate(numeros):
            if num == mayor:
                empatados.append(posiciones[i])
        return empatados
    return None

def confirmar_numeros(a, b, c):
    while True:
        print("\n" + "="*40)
        print("         CONFIRMACIÓN")
        print("="*40)
        print(f"Primer número:  {a}")
        print(f"Segundo número: {b}")
        print(f"Tercer número:  {c}")
        print("="*40)
        
        opcion = input("\n¿Los datos son correctos? (s/n) o escriba el número a editar (1/2/3): ").lower().strip()
        
        if opcion in ['s', 'si', 'sí', 'y', 'yes']:
            return a, b, c
        elif opcion in ['n', 'no']:
            print("📝 Vamos a reingresar todos los números...")
            return None, None, None
        elif opcion == '1':
            print(f"Valor actual del primer número: {a}")
            a = obtener_numero(1)
        elif opcion == '2':
            print(f"Valor actual del segundo número: {b}")
            b = obtener_numero(2)
        elif opcion == '3':
            print(f"Valor actual del tercer número: {c}")
            c = obtener_numero(3)
        else:
            print(" Opción no válida. Use 's' para confirmar, 'n' para reingresar todos, o '1'/'2'/'3' para editar específicos")

def mostrar_resultado(a, b, c):
    print("\n" + "="*40)
    print("           RESULTADO")
    print("="*40)
    
    print(f"Números confirmados: {a}, {b}, {c}")
    
    mayor, posicion = comparar_numeros(a, b, c)
    empates = verificar_empates(a, b, c, mayor)
    
    if empates:
        print(f"✨ Hay empate en el valor más alto: {mayor}")
        print(f"   Posiciones empatadas: {' y '.join(empates)}")
    else:
        print(f"🏆 El número mayor es: {mayor} (en {posicion} lugar)")
    
    print("="*40)

def main():
    print(" COMPARADOR DE TRES NÚMEROS")
    print("-" * 30)
    print("Este programa determinará cuál de los tres números es mayor\n")
    
    while True:
        try:
            num1 = obtener_numero(1)
            num2 = obtener_numero(2)
            num3 = obtener_numero(3)
            
            while True:
                num1_conf, num2_conf, num3_conf = confirmar_numeros(num1, num2, num3)
                
                if num1_conf is None: 
                    num1 = obtener_numero(1)
                    num2 = obtener_numero(2)
                    num3 = obtener_numero(3)
                else:  
                    num1, num2, num3 = num1_conf, num2_conf, num3_conf
                    break
            
      
            mostrar_resultado(num1, num2, num3)
            

            continuar = input("\n¿Desea comparar otros números? (s/n): ").lower().strip()
            if continuar not in ['s', 'si', 'sí', 'y', 'yes']:
                print("\n Programa finalizado. ¡Gracias por usar el comparador!")
                break
            
            print("\n" + "-"*50)
            
        except KeyboardInterrupt:
            print("\n\n  Programa interrumpido por el usuario")
            break
        except Exception as e:
            print(f"\n Error inesperado: {e}")
            continuar = input("¿Desea intentar nuevamente? (s/n): ").lower().strip()
            if continuar not in ['s', 'si', 'sí', 'y', 'yes']:
                break

if __name__ == "__main__":
    main()