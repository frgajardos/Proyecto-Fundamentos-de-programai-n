"""Programa de finanzas personales.

Registra transacciones de tipo ingreso o egreso, las clasifica por
categoria, permite consultarlas, buscarlas y eliminarlas, y calcula
el balance financiero del periodo registrado.

CATEGORIAS = ["Salario", "Comida", "Transporte", "Vivienda",
              "Entretenimiento", "Salud", "Educacion", "Otros"]

# Indices de las columnas de cada fila de la matriz de transacciones
COL_TIPO = 0
COL_MONTO = 1
COL_CATEGORIA = 2
COL_DESCRIPCION = 3

LIMITE_GASTO_EXCESIVO = 0.8   # 80 % de los ingresos
ANCHO_BARRA = 30              # caracteres maximos de una barra del grafico


# ---------------------------------------------------------------------------
# Validaciones
# ---------------------------------------------------------------------------

def es_opcion_valida(tipo_movimiento):
    """Devuelve True si la opcion es 1 (ingreso) o 2 (egreso)."""
    return tipo_movimiento == 1 or tipo_movimiento == 2


def es_monto_valido(monto):
    """Devuelve True si el monto es mayor que 0."""
    return monto > 0


def es_categoria_valida(indice):
    """Devuelve True si el indice corresponde a una categoria existente."""
    return 1 <= indice <= len(CATEGORIAS)


# ---------------------------------------------------------------------------
# Lectura segura de datos (strings -> numeros)
# ---------------------------------------------------------------------------

def leer_entero(mensaje):
    """Pide un entero y lo vuelve a pedir mientras el texto no sea numerico."""
    texto = input(mensaje).strip()
    while not texto.isdigit():
        print("Debe escribir un numero entero. Intente de nuevo.")
        texto = input(mensaje).strip()
    return int(texto)


def leer_decimal(mensaje):
    """Pide un numero decimal; acepta coma o punto como separador."""
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("Debe escribir un numero valido (ej. 150.50).")


# ---------------------------------------------------------------------------
# Calculos financieros
# ---------------------------------------------------------------------------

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
        if fila[COL_TIPO] == "ingreso":
            total_ingresos += fila[COL_MONTO]
            num_ingresos += 1
        else:
            total_egresos += fila[COL_MONTO]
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
    return total_egresos > total_ingresos * LIMITE_GASTO_EXCESIVO


def construir_matriz_categorias(transacciones):
    """Crea una matriz de len(CATEGORIAS) x 3 donde cada fila es
    [total_ingresos, total_egresos, cantidad_de_movimientos]."""
    matriz = []
    for _ in range(len(CATEGORIAS)):
        matriz.append([0.0, 0.0, 0])

    for fila in transacciones:
        i = CATEGORIAS.index(fila[COL_CATEGORIA])
        if fila[COL_TIPO] == "ingreso":
            matriz[i][0] += fila[COL_MONTO]
        else:
            matriz[i][1] += fila[COL_MONTO]
        matriz[i][2] += 1
    return matriz


def egresos_ordenados(transacciones):
    """Devuelve una lista con solo los egresos, del mas alto al mas bajo."""
    egresos = []
    for fila in transacciones:
        if fila[COL_TIPO] == "egreso":
            egresos.append(fila)
    egresos.sort(key=lambda f: f[COL_MONTO], reverse=True)
    return egresos


# ---------------------------------------------------------------------------
# Entrada de datos del usuario
# ---------------------------------------------------------------------------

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
    for i in range(len(CATEGORIAS)):
        print(f"  {i + 1}. {CATEGORIAS[i]}")
    indice = leer_entero("Elija la categoria: ")
    while not es_categoria_valida(indice):
        print(f"Elija un numero entre 1 y {len(CATEGORIAS)}.")
        indice = leer_entero("Elija la categoria: ")
    return CATEGORIAS[indice - 1]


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


# ---------------------------------------------------------------------------
# Acciones del menu
# ---------------------------------------------------------------------------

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
        signo = "+" if fila[COL_TIPO] == "ingreso" else "-"
        print(f"{i:>3} | {fila[COL_TIPO]:<8} | {signo}${fila[COL_MONTO]:>10,.2f} | "
              f"{fila[COL_CATEGORIA]:<15} | {fila[COL_DESCRIPCION]}")


def buscar_transacciones(transacciones):
    """Busca un texto dentro de la descripcion o la categoria."""
    texto = input("Texto a buscar: ").strip().lower()
    encontradas = []
    for fila in transacciones:
        if texto in fila[COL_DESCRIPCION].lower() or texto in fila[COL_CATEGORIA].lower():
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
    print(f"Se elimino: {eliminada[COL_TIPO]} de ${eliminada[COL_MONTO]:,.2f}.")


def mostrar_reporte_categorias(transacciones):
    """Muestra la matriz por categoria y un grafico de barras de egresos."""
    matriz = construir_matriz_categorias(transacciones)

    print(f"\n{'Categoria':<15} | {'Ingresos':>12} | {'Egresos':>12} | Mov.")
    print("-" * 52)
    for i in range(len(matriz)):
        if matriz[i][2] > 0:
            print(f"{CATEGORIAS[i]:<15} | {matriz[i][0]:>12,.2f} | "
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
                largo = int(matriz[i][1] / mayor_egreso * ANCHO_BARRA)
                barra = "#" * max(largo, 1)
                print(f"{CATEGORIAS[i]:<15} {barra} ${matriz[i][1]:,.2f}")


def mostrar_top_gastos(transacciones, cantidad=3):
    """Muestra los egresos mas altos."""
    egresos = egresos_ordenados(transacciones)
    if len(egresos) == 0:
        print("No hay egresos registrados.")
        return
    print(f"\nTop {min(cantidad, len(egresos))} gastos mas altos:")
    for i in range(min(cantidad, len(egresos))):
        fila = egresos[i]
        print(f"  {i + 1}. ${fila[COL_MONTO]:,.2f} - {fila[COL_CATEGORIA]} "
              f"({fila[COL_DESCRIPCION]})")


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


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------

OPCIONES_MENU = [
    "Registrar transacciones",
    "Ver historial",
    "Buscar transaccion",
    "Eliminar transaccion",
    "Reporte por categoria",
    "Top gastos",
    "Resumen financiero",
    "Salir",
]


def mostrar_menu():
    """Imprime el menu principal con un ciclo for."""
    print("\n" + " MENU PRINCIPAL ".center(40, "-"))
    for i in range(len(OPCIONES_MENU)):
        print(f"{i + 1}. {OPCIONES_MENU[i]}")


def main():
    """Ejecuta el menu principal hasta que el usuario elija salir."""
    transacciones = []   # matriz: cada fila = [tipo, monto, categoria, descripcion]
    opcion = 0

    while opcion != len(OPCIONES_MENU):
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
        elif opcion == len(OPCIONES_MENU):
            mostrar_resumen(transacciones)
            print("Gracias por usar el programa. Hasta luego!")
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()
