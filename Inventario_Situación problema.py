"""
Situación problema: Inventarios
TC1037. Pensamiento algorítmico - Tecnológico de Monterrey

Giro del establecimiento: Papelería
Equipo:
Marcelo Nieto Ibarra A01614048
Santiago Vasquez A01614108
Sofia Anguiano A01614403
Emilia humara A01613768

Solo se usan: condicionales, ciclos, listas y funciones.
"""

nombres = ["Cuaderno", "Pluma", "Lápiz", "Goma",
           "Folder tamaño carta", "Marcatextos"]
precios = [45.50, 8.00, 5.50, 6.00, 3.50, 15.00]
existencias = [30, 100, 80, 50, 120, 40]
vendidos = [0, 0, 0, 0, 0, 0]


def leer_entero(mensaje):
    """Pide un número entero. Regresa el entero, o None si la entrada no es válida.
    Acepta el signo '-' para poder detectar y rechazar cantidades negativas."""
    texto = input(mensaje).strip()
    if texto.startswith("-"):
        sin_signo = texto[1:]
        if sin_signo.isdigit():
            return -int(sin_signo)
        return None
    if texto.isdigit():
        return int(texto)
    return None


def mostrar_inventario():
    """Opción 3: muestra todos los productos en formato de tabla."""
    print("\n" + "=" * 70)
    print(f"{'No.':<4}{'Producto':<24}{'Precio':>10}{'Stock':>10}{'Vendidas':>12}")
    print("-" * 70)
    for i in range(len(nombres)):
        print(f"{i + 1:<4}{nombres[i]:<24}{'$' + format(precios[i], '.2f'):>10}"
              f"{existencias[i]:>10}{vendidos[i]:>12}")
    print("=" * 70)


def seleccionar_producto():
    """Pide al usuario el número de un producto. Regresa su índice o -1 si es inválido."""
    mostrar_inventario()
    numero = leer_entero("Número del producto: ")
    if numero is None or numero < 1 or numero > len(nombres):
        print("Producto no válido.")
        return -1
    return numero - 1


def registrar_venta():
    """Opción 1: valida cantidad y stock, descuenta existencias y acumula ventas."""
    indice = seleccionar_producto()
    if indice == -1:
        return
    cantidad = leer_entero("Cantidad a vender: ")
    if cantidad is None:
        print("Error: debes ingresar un número entero.")
    elif cantidad < 0:
        print("Error: la cantidad no puede ser negativa.")
    elif cantidad == 0:
        print("Error: la cantidad debe ser mayor a cero.")
    elif cantidad > existencias[indice]:
        print(f"Error: stock insuficiente. Solo hay {existencias[indice]} unidades.")
    else:
        existencias[indice] = existencias[indice] - cantidad
        vendidos[indice] = vendidos[indice] + cantidad
        total = cantidad * precios[indice]
        print(f"Venta registrada: {cantidad} x {nombres[indice]} = ${total:.2f}")


def registrar_reabastecimiento():
    """Opción 2: incrementa la existencia de un producto (cantidad > 0)."""
    indice = seleccionar_producto()
    if indice == -1:
        return
    cantidad = leer_entero("Cantidad que llegó al almacén: ")
    if cantidad is None:
        print("Error: debes ingresar un número entero.")
    elif cantidad <= 0:
        print("Error: la cantidad debe ser mayor a cero.")
    else:
        existencias[indice] = existencias[indice] + cantidad
        print(f"Reabastecimiento registrado. {nombres[indice]} ahora tiene "
              f"{existencias[indice]} unidades.")


def mostrar_menu():
    print("\n===== INVENTARIO - PAPELERÍA =====")
    print("1. Registrar una venta")
    print("2. Registrar llegada de artículos (reabastecimiento)")
    print("3. Consultar el inventario disponible")
    print("4. Salir")


def main():
    opcion = ""
    while opcion != "4":
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            registrar_venta()
        elif opcion == "2":
            registrar_reabastecimiento()
        elif opcion == "3":
            mostrar_inventario()
        elif opcion == "4":
            print("Programa terminado. ¡Hasta luego!")
        else:
            print("Opción no válida. Intenta de nuevo.")


main()
