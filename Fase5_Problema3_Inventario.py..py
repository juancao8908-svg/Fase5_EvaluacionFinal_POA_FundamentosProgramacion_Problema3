# Curso: Fundamentos de Programacion
# Codigo del curso: 213022
# Actividad: Fase 5 - Evaluacion Final POA
# Problema No. 3: Gestion de inventario y reabastecimiento
#
# Estudiante: Juan Carlos Ortiz
# Codigo del estudiante: __________________________
# Grupo: __________________________
# Tutor: __________________________
# Fecha: __________________________
#
# Codigo fuente: Elaboracion propia
# ==============================================================


# ==============================================================
# 1. FUNCION PARA VALIDAR NUMEROS ENTEROS
# ==============================================================

def ingresar_numero(mensaje):

    while True:
        try:
            numero = int(input(mensaje))

            if numero >= 0:
                return numero
            else:
                print("Error: ingrese un numero mayor o igual a cero.")

        except ValueError:
            print("Error: debe ingresar un numero entero.")


# ==============================================================
# 2. FUNCION PARA INGRESAR LOS CINCO ARTICULOS
# ==============================================================

def ingresar_inventario():

    # Crear matriz vacia
    inventario = []

    print("\n================================================")
    print("             INGRESO DEL INVENTARIO")
    print("================================================")

    for i in range(5):

        print("\nArticulo No.", i + 1)

        codigo = input("Codigo del articulo: ").strip()

        # Validar que el codigo no este vacio ni repetido
        while codigo == "" or any(a[0] == codigo for a in inventario):
            print("Error: codigo vacio o repetido.")
            codigo = input("Ingrese otro codigo: ").strip()

        nombre = input("Nombre del articulo: ").strip()

        # Validar que el nombre no este vacio
        while nombre == "":
            print("El nombre no puede estar vacio.")
            nombre = input("Nombre del articulo: ").strip()

        stock_actual = ingresar_numero("Stock actual: ")
        stock_minimo = ingresar_numero("Stock minimo requerido: ")

        # Estructura obligatoria:
        # [codigo, nombre, stock_actual, stock_minimo]
        articulo = [codigo, nombre, stock_actual, stock_minimo]

        # Agregar articulo a la matriz
        inventario.append(articulo)

    print("\nInventario registrado correctamente.")

    return inventario


# ==============================================================
# 3. FUNCION PARA MOSTRAR EL ESTADO DEL INVENTARIO
# ==============================================================

def mostrar_estado_inventario(inventario):

    print("\n==============================================================")
    print("                 ESTADO ACTUAL DEL INVENTARIO")
    print("==============================================================")

    print("{:<12} {:<22} {:>15} {:>15}".format(
        "CODIGO",
        "ARTICULO",
        "STOCK ACTUAL",
        "STOCK MINIMO"
    ))

    print("-" * 70)

    for articulo in inventario:

        # Indice 0: codigo del articulo
        codigo = articulo[0]

        # Indice 1: nombre del articulo
        nombre = articulo[1]

        # Indice 2: stock actual
        stock_actual = articulo[2]

        # Indice 3: stock minimo requerido
        stock_minimo = articulo[3]

        print("{:<12} {:<22} {:>15} {:>15}".format(
            codigo,
            nombre,
            stock_actual,
            stock_minimo
        ))

    print("-" * 70)


# ==============================================================
# 4. FUNCION PARA REGISTRAR LAS CINCO VENTAS
# ==============================================================

def registrar_ventas(inventario):

    print("\n================================================")
    print("                 REGISTRO DE VENTAS")
    print("================================================")

    for i in range(5):

        print("\nVenta No.", i + 1)

        codigo_buscar = input("Codigo del articulo: ").strip()
        cantidad_vendida = ingresar_numero("Cantidad vendida: ")

        encontrado = False

        # Buscar el articulo en la matriz
        for articulo in inventario:

            # Indice 0: codigo del articulo
            if articulo[0] == codigo_buscar:

                encontrado = True

                # Indice 2: stock actual
                if cantidad_vendida > 0 and cantidad_vendida <= articulo[2]:

                    # Descontar las unidades vendidas
                    articulo[2] = articulo[2] - cantidad_vendida

                    print("\nVenta registrada correctamente.")
                    print("Unidades vendidas:", cantidad_vendida)
                    print("Stock restante:", articulo[2])

                elif cantidad_vendida == 0:

                    print("\nAviso: la cantidad debe ser mayor que cero.")

                else:

                    print("\nAviso: no hay existencias suficientes.")
                    print("Stock disponible:", articulo[2])

                break

        if not encontrado:
            print("\nAviso: el codigo del articulo no existe.")

        # Mostrar el inventario despues de cada venta
        print("\nInventario actualizado despues de la venta", i + 1)
        mostrar_estado_inventario(inventario)

    print("\n================================================")
    print("             CINCO VENTAS FINALIZADAS")
    print("================================================")


# ==============================================================
# 5. FUNCION MODULAR PARA CALCULAR LA CANTIDAD A SOLICITAR
# ==============================================================

def calcular_cantidad_pedir(stock_actual, stock_minimo):

    # Si el stock actual es menor al minimo requerido
    if stock_actual < stock_minimo:

        return stock_minimo - stock_actual

    # Si el stock es igual o superior al minimo requerido
    else:

        return 0


# ==============================================================
# 6. FUNCION PARA MOSTRAR EL REPORTE FINAL DE REABASTECIMIENTO
# ==============================================================

def mostrar_reporte(inventario):

    # Acumular el total de unidades que se deben solicitar
    total_solicitar = 0

    print("\n")
    print("=" * 90)
    print("          REPORTE FINAL DE INVENTARIO Y REABASTECIMIENTO")
    print("=" * 90)

    print("{:<12} {:<22} {:>12} {:>12} {:>20}".format(
        "CODIGO",
        "ARTICULO",
        "STOCK ACTUAL",
        "STOCK MINIMO",
        "CANTIDAD A SOLICITAR"
    ))

    print("-" * 90)

    # Recorrer todos los articulos de la matriz
    for articulo in inventario:

        # Indice 0: codigo del articulo
        codigo = articulo[0]

        # Indice 1: nombre del articulo
        nombre = articulo[1]

        # Indice 2: stock actualizado despues de las ventas
        stock_actual = articulo[2]

        # Indice 3: stock minimo requerido
        stock_minimo = articulo[3]

        # Calcular las unidades que se deben solicitar
        cantidad_pedir = calcular_cantidad_pedir(
            stock_actual,
            stock_minimo
        )

        # Acumular el total del pedido
        total_solicitar += cantidad_pedir

        # Mostrar la cantidad que se debe solicitar por articulo
        print("{:<12} {:<22} {:>12} {:>12} {:>20}".format(
            codigo,
            nombre,
            stock_actual,
            stock_minimo,
            cantidad_pedir
        ))

    print("-" * 90)

    # Mostrar el total general de unidades a solicitar
    print("\n================================================")
    print("                 RESUMEN DEL PEDIDO")
    print("================================================")

    print("TOTAL DE UNIDADES QUE DEBE SOLICITAR:", total_solicitar)

    print("================================================")
    print("          REPORTE GENERADO CORRECTAMENTE")
    print("================================================")


# ==============================================================
# 7. PROGRAMA PRINCIPAL
# ==============================================================

def main():

    print("\n================================================")
    print("          SISTEMA DE GESTION DE INVENTARIO")
    print("================================================")

    # ETAPA 1: ingresar los cinco articulos
    inventario = ingresar_inventario()

    # Mostrar inventario inicial
    print("\nINVENTARIO INICIAL REGISTRADO")
    mostrar_estado_inventario(inventario)

    # ETAPA 2: registrar las cinco ventas
    registrar_ventas(inventario)

    # ETAPA 3: mostrar cantidades a solicitar por articulo
    # y el total general del pedido
    mostrar_reporte(inventario)

    # Mantener abierta la ventana de ejecucion
    input("\nPresione ENTER para finalizar el programa...")


# ==============================================================
# 8. EJECUCION DEL PROGRAMA
# ==============================================================

if __name__ == "__main__":

    main()


# ==============================================================
# FIN DEL PROGRAMA
# ==============================================================
