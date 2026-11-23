"""Programa de finanzas personales.

Registra transacciones de tipo ingreso o egreso, las clasifica por
categoria, permite consultarlas, buscarlas y eliminarlas, y calcula
el balance financiero del periodo registrado.
Las transacciones se guardan en un archivo de texto para no perderlas
al cerrar el programa, y el resumen se puede exportar a un reporte."""

import os

# Lista con las categorias en las que se puede clasificar cada movimiento

categorias = ["Salario", "Comida", "Transporte", "Hogar",
              "Entretenimiento", "Salud", "Educacion", "Otros"]

# Indices de las columnas de cada fila de la matriz de transacciones
colum_tipo = 0
colum_monto = 1
colum_categoria = 2
colum_descripcion = 3

# Valores fijos que usa el programa para las alertas y el grafico

limite_gasto = 0.8   # 80 % de los ingresos
ancho_barra = 30              # caracteres maximos de una barra del grafico

# Archivos que usa el programa
archivo_datos = "transacciones.txt"      # aqui se guardan las transacciones
archivo_reporte = "reporte_financiero.txt"  # aqui se exporta el resumen
separador = ";"                           # separa los campos de cada linea


# Validaciones

def es_opcion_valida(tipo_movimiento):
    """Devuelve True si la opcion es 1 (ingreso) o 2 (egreso)."""
    return tipo_movimiento == 1 or tipo_movimiento == 2


def es_monto_valido(monto):
    """Devuelve True si el monto es mayor que 0."""
    return monto > 0


def es_categoria_valida(indice):
    """Devuelve True si el indice corresponde a una categoria existente."""
    return 1 <= indice <= len(categorias)


# Lectura segura de datos (strings -> numeros)

def leer_entero(mensaje):
    """Pide un entero y lo vuelve a pedir mientras el texto no sea numerico."""
    texto = input(mensaje).strip()
    while not texto.isdigit():
        # isdigit() revisa que el texto solo tenga numeros; si no, se vuelve a pedir
        print("Debe escribir un numero entero. Intente de nuevo.")
        texto = input(mensaje).strip()
    return int(texto)


def leer_decimal(mensaje):
    """Pide un numero decimal; acepta coma o punto como separador."""
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        # Si float() falla, se muestra un aviso en lugar de que el programa falle
        try:
            return float(texto)
        except ValueError:
            print("Debe escribir un numero valido (ej. 150.50).")

# Calculos financieros

def obtener_tipo_movimiento(tipo_movimiento):
    """Convierte el identificador (1 o 2) en el texto del tipo de movimiento."""
    if tipo_movimiento == 1:
        return "ingreso"
    return "egreso"


def calcular_totales(transacciones):
    """Recorre la matriz de transacciones y devuelve
    (total_ingresos, total_egresos, num_ingresos, num_egresos)."""
    total_ingresos = 0
    total_egresos = 0
    num_ingresos = 0
    num_egresos = 0
    for fila in transacciones:
        if fila[colum_tipo] == "ingreso":
            total_ingresos += fila[colum_monto]
            num_ingresos += 1
        else:
            total_egresos += fila[colum_monto]
            num_egresos += 1
    return total_ingresos, total_egresos, num_ingresos, num_egresos


def calcular_balance(total_ingresos, total_egresos):
    """Calcula el balance a partir de los ingresos y egresos totales."""
    return total_ingresos - total_egresos


def determinar_situacion(balance):
    """Determina la situacion financiera segun el balance calculado."""
    if balance > 1000:
        return "Ahorro solido"
    elif balance >= 0:
        return "Ahorro"
    elif balance >= -500:
        return "Alerta"
    else:
        return "Deficit"


def porcentaje_ahorro(total_ingresos, total_egresos):
    """Porcentaje de los ingresos que se conservo como ahorro.
    Devuelve -1 si no hay ingresos (evita dividir entre 0)."""
    if not es_monto_valido(total_ingresos):
        return -1
    balance = calcular_balance(total_ingresos, total_egresos)
    return (balance / total_ingresos) * 100


def hay_gasto_excesivo(total_ingresos, total_egresos):
    """True si los egresos superan el 80 % de los ingresos.
    Sin ingresos, es excesivo siempre que haya egresos."""
    if not es_monto_valido(total_ingresos):
        return total_egresos > 0
    return total_egresos > total_ingresos * limite_gasto


def construir_matriz_categorias(transacciones):
    """Crea una matriz de len(CATEGORIAS) x 3 donde cada fila es
    [total_ingresos, total_egresos, cantidad_de_movimientos]."""
    matriz = []
    for _ in range(len(categorias)):
        matriz.append([0.0, 0.0, 0])

    for fila in transacciones:
        i = categorias.index(fila[colum_categoria])
        if fila[colum_tipo] == "ingreso":
            matriz[i][0] += fila[colum_monto]
        else:
            matriz[i][1] += fila[colum_monto]
        matriz[i][2] += 1
    return matriz


def egresos_ordenados(transacciones):
    """Devuelve una lista con solo los egresos, del mas alto al mas bajo."""
    egresos = []
    for fila in transacciones:
        if fila[colum_tipo] == "egreso":
            egresos.append(fila)
    egresos.sort(key=lambda f: f[colum_monto], reverse=True)
    return egresos

# Entrada de datos del usuario

def pedir_monto():
    """Pide el monto y lo vuelve a pedir mientras no sea mayor que 0."""
    monto = leer_decimal("Ingrese el monto de su transaccion: ")
    while not es_monto_valido(monto):
        print("El monto debe ser mayor a 0. Intente de nuevo.")
        monto = leer_decimal("Ingrese el monto de su transaccion: ")
    return monto


def pedir_opcion():
    """Muestra el menu de tipo y vuelve a pedir mientras no sea 1 o 2."""
    print("1. Mi transaccion es un ingreso")
    print("2. Mi transaccion es un egreso")
    tipo = leer_entero("Ingrese el numero de la opcion (1/2): ")
    while not es_opcion_valida(tipo):
        print("Opcion no valida. Escriba 1 (Ingreso) o 2 (Egreso).")
        tipo = leer_entero("Ingrese el numero de la opcion (1/2): ")
    return tipo


def pedir_categoria():
    """Muestra las categorias con un ciclo for y pide una valida."""
    print("Categorias disponibles:")
    for i in range(len(categorias)):
        print(f"  {i + 1}. {categorias[i]}")
    indice = leer_entero("Elija la categoria: ")
    while not es_categoria_valida(indice):
        print(f"Elija un numero entre 1 y {len(categorias)}.")
        indice = leer_entero("Elija la categoria: ")
    return categorias[indice - 1]


def pedir_descripcion():
    """Pide una descripcion corta; si se deja vacia usa 'Sin descripcion'."""
    texto = input("Descripcion breve (opcional): ").strip()
    if texto == "":
        return "Sin descripcion"
    return texto.capitalize()[:40]   # se limita a 40 caracteres


def pedir_si_no(mensaje):
    """Repite la pregunta mientras la respuesta no sea 'si' o 'no'."""
    respuesta = input(mensaje).strip().lower()
    while respuesta not in ("si", "sí", "no"):
        print("Respuesta no valida. Escriba si o no.")
        respuesta = input(mensaje).strip().lower()
    return respuesta != "no"

# Acciones del menu

def registrar_transaccion(transacciones):
    """Pide los datos y agrega una nueva fila a la matriz de transacciones."""
    seguir = True
    while seguir:
        monto = pedir_monto()
        tipo = obtener_tipo_movimiento(pedir_opcion())
        categoria = pedir_categoria()
        descripcion = pedir_descripcion()

        transacciones.append([tipo, monto, categoria, descripcion])
        print(f"Se registro un {tipo} de ${monto:,.2f} en '{categoria}'.")

        seguir = pedir_si_no("Desea registrar otra transaccion? (si/no): ")


def mostrar_historial(transacciones):
    """Imprime todas las transacciones en forma de tabla."""
    if len(transacciones) == 0:
        print("No hay transacciones registradas.")
        return

    encabezado = f"{'#':>3} | {'Tipo':<8} | {'Monto':>12} | {'Categoria':<15} | Descripcion"
    print("\n" + encabezado)
    print("-" * len(encabezado))
    for i, fila in enumerate(transacciones, start=1):
        signo = "+" if fila[colum_tipo] == "ingreso" else "-"
        print(f"{i:>3} | {fila[colum_tipo]:<8} | {signo}${fila[colum_monto]:>10,.2f} | "
              f"{fila[colum_categoria]:<15} | {fila[colum_descripcion]}")


def buscar_transacciones(transacciones):
    """Busca un texto dentro de la descripcion o la categoria."""
    texto = input("Texto a buscar: ").strip().lower()
    encontradas = []
    for fila in transacciones:
        if texto in fila[colum_descripcion].lower() or texto in fila[colum_categoria].lower():
            encontradas.append(fila)

    if len(encontradas) == 0:
        print(f"No se encontraron transacciones con '{texto}'.")
    else:
        print(f"Se encontraron {len(encontradas)} coincidencia(s):")
        mostrar_historial(encontradas)


def eliminar_transaccion(transacciones):
    """Elimina una transaccion por su numero en el historial."""
    if len(transacciones) == 0:
        print("No hay transacciones para eliminar.")
        return
    mostrar_historial(transacciones)
    numero = leer_entero("Numero de la transaccion a eliminar (0 = cancelar): ")
    while numero > len(transacciones):
        print("Ese numero no existe.")
        numero = leer_entero("Numero de la transaccion a eliminar (0 = cancelar): ")
    if numero == 0:
        print("Operacion cancelada.")
        return
    eliminada = transacciones.pop(numero - 1)
    print(f"Se elimino: {eliminada[colum_tipo]} de ${eliminada[colum_monto]:,.2f}.")


def mostrar_reporte_categorias(transacciones):
    """Muestra la matriz por categoria y un grafico de barras de egresos."""
    matriz = construir_matriz_categorias(transacciones)

    print(f"\n{'Categoria':<15} | {'Ingresos':>12} | {'Egresos':>12} | Mov.")
    print("-" * 52)
    for i in range(len(matriz)):
        if matriz[i][2] > 0:
            print(f"{categorias[i]:<15} | {matriz[i][0]:>12,.2f} | "
                  f"{matriz[i][1]:>12,.2f} | {matriz[i][2]}")

    # Grafico de barras con strings: "#" repetido segun el egreso
    mayor_egreso = 0
    for fila in matriz:
        if fila[1] > mayor_egreso:
            mayor_egreso = fila[1]

    if mayor_egreso > 0:
        print("\nGastos por categoria:")
        for i in range(len(matriz)):
            if matriz[i][1] > 0:
                largo = int(matriz[i][1] / mayor_egreso * ancho_barra)
                barra = "#" * max(largo, 1)
                print(f"{categorias[i]:<15} {barra} ${matriz[i][1]:,.2f}")


def mostrar_top_gastos(transacciones, cantidad=3):
    """Muestra los egresos mas altos."""
    egresos = egresos_ordenados(transacciones)
    if len(egresos) == 0:
        print("No hay egresos registrados.")
        return
    print(f"\nTop {min(cantidad, len(egresos))} gastos mas altos:")
    for i in range(min(cantidad, len(egresos))):
        fila = egresos[i]
        print(f"  {i + 1}. ${fila[colum_monto]:,.2f} - {fila[colum_categoria]} "
              f"({fila[colum_descripcion]})")


def mostrar_resumen(transacciones):
    """Muestra el resumen financiero general."""
    total_ing, total_egr, num_ing, num_egr = calcular_totales(transacciones)
    balance = calcular_balance(total_ing, total_egr)
    porcentaje = porcentaje_ahorro(total_ing, total_egr)

    titulo = " RESUMEN FINANCIERO "
    print("\n" + titulo.center(40, "="))
    print(f"Ingresos registrados: {num_ing}")
    print(f"Egresos registrados:  {num_egr}")
    print(f"Total de ingresos:    ${total_ing:,.2f}")
    print(f"Total de egresos:     ${total_egr:,.2f}")
    print(f"Balance:              ${balance:,.2f}")
    print(f"Situacion financiera: {determinar_situacion(balance).upper()}")

    if porcentaje == -1:
        print("Porcentaje ahorrado: no se registraron ingresos.")
    else:
        print(f"Porcentaje ahorrado:  {porcentaje:.1f}%")

    if hay_gasto_excesivo(total_ing, total_egr):
        print("Alerta: tus egresos son muy altos respecto a tus ingresos.")
    print("=" * 40)


# Manejo de archivos

def guardar_transacciones(transacciones):
    """Escribe cada transaccion en una linea del archivo de datos,
    con sus campos separados por ';' (ej. ingreso;5000.0;Salario;Quincena)."""
    try:
        with open(archivo_datos, "w", encoding="utf-8") as archivo:
            for fila in transacciones:
                # Se quita el separador de la descripcion para no romper la linea
                descripcion = fila[colum_descripcion].replace(separador, ",")
                linea = (f"{fila[colum_tipo]}{separador}{fila[colum_monto]}"
                         f"{separador}{fila[colum_categoria]}{separador}{descripcion}\n")
                archivo.write(linea)
        print(f"Se guardaron {len(transacciones)} transaccion(es) en '{archivo_datos}'.")
    except OSError:
        print("Error: no se pudo guardar el archivo de datos.")


def cargar_transacciones():
    """Lee el archivo de datos y devuelve la matriz de transacciones.
    Si el archivo no existe, devuelve una lista vacia.
    Las lineas dañadas se ignoran y se avisa cuantas fueron."""
    transacciones = []
    if not os.path.exists(archivo_datos):
        return transacciones

    lineas_invalidas = 0
    try:
        with open(archivo_datos, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                partes = linea.strip().split(separador)
                if len(partes) != 4:
                    lineas_invalidas += 1
                    continue
                tipo, monto_texto, categoria, descripcion = partes
                try:
                    monto = float(monto_texto)
                except ValueError:
                    lineas_invalidas += 1
                    continue
                if tipo not in ("ingreso", "egreso") or categoria not in categorias:
                    lineas_invalidas += 1
                    continue
                transacciones.append([tipo, monto, categoria, descripcion])
    except OSError:
        print("Error: no se pudo leer el archivo de datos.")
        return []

    print(f"Se cargaron {len(transacciones)} transaccion(es) de '{archivo_datos}'.")
    if lineas_invalidas > 0:
        print(f"Aviso: se ignoraron {lineas_invalidas} linea(s) con formato incorrecto.")
    return transacciones


def exportar_reporte(transacciones):
    """Crea un archivo de texto con el historial y el resumen financiero."""
    total_ing, total_egr, num_ing, num_egr = calcular_totales(transacciones)
    balance = calcular_balance(total_ing, total_egr)
    porcentaje = porcentaje_ahorro(total_ing, total_egr)

    lineas = []
    lineas.append(" REPORTE FINANCIERO ".center(50, "="))
    lineas.append("")
    lineas.append("HISTORIAL DE TRANSACCIONES")
    for i, fila in enumerate(transacciones, start=1):
        signo = "+" if fila[colum_tipo] == "ingreso" else "-"
        lineas.append(f"{i:>3}. {signo}${fila[colum_monto]:,.2f} | "
                      f"{fila[colum_categoria]} | {fila[colum_descripcion]}")
    if len(transacciones) == 0:
        lineas.append("  (sin transacciones)")
    lineas.append("")
    lineas.append("RESUMEN")
    lineas.append(f"Ingresos registrados: {num_ing}")
    lineas.append(f"Egresos registrados:  {num_egr}")
    lineas.append(f"Total de ingresos:    ${total_ing:,.2f}")
    lineas.append(f"Total de egresos:     ${total_egr:,.2f}")
    lineas.append(f"Balance:              ${balance:,.2f}")
    lineas.append(f"Situacion financiera: {determinar_situacion(balance).upper()}")
    if porcentaje == -1:
        lineas.append("Porcentaje ahorrado:  sin ingresos")
    else:
        lineas.append(f"Porcentaje ahorrado:  {porcentaje:.1f}%")
    lineas.append("=" * 50)

    try:
        with open(archivo_reporte, "w", encoding="utf-8") as archivo:
            archivo.write("\n".join(lineas) + "\n")
        print(f"Reporte exportado a '{archivo_reporte}'.")
    except OSError:
        print("Error: no se pudo crear el reporte.")


# Programa principal

op_menu = [
    "Registrar transacciones",
    "Ver historial",
    "Buscar transaccion",
    "Eliminar transaccion",
    "Reporte por categoria",
    "Top gastos",
    "Resumen financiero",
    "Guardar transacciones",
    "Exportar reporte a archivo",
    "Salir",
]

def mostrar_menu():
    """Imprime el menu principal con un ciclo for."""
    print("\n" + " MENU PRINCIPAL ".center(40, "-"))
    for i in range(len(op_menu)):
        print(f"{i + 1}. {op_menu[i]}")


def main():
    """Ejecuta el menu principal hasta que el usuario elija salir."""
    # matriz: cada fila = [tipo, monto, categoria, descripcion]
    transacciones = cargar_transacciones()
    opcion = 0

    while opcion != len(op_menu):
        mostrar_menu()
        opcion = leer_entero("Elija una opcion: ")

        if opcion == 1:
            registrar_transaccion(transacciones)
        elif opcion == 2:
            mostrar_historial(transacciones)
        elif opcion == 3:
            buscar_transacciones(transacciones)
        elif opcion == 4:
            eliminar_transaccion(transacciones)
        elif opcion == 5:
            mostrar_reporte_categorias(transacciones)
        elif opcion == 6:
            mostrar_top_gastos(transacciones)
        elif opcion == 7:
            mostrar_resumen(transacciones)
        elif opcion == 8:
            guardar_transacciones(transacciones)
        elif opcion == 9:
            exportar_reporte(transacciones)
        elif opcion == len(op_menu):
            mostrar_resumen(transacciones)
            guardar_transacciones(transacciones)   # se guarda al salir
            print("Gracias por usar el programa. Hasta luego!")
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()
