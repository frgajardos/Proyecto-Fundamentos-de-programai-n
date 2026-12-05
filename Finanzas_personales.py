"""Programa de finanzas personales.

Registra transacciones de tipo ingreso o egreso y calcula
el balance financiero del periodo registrado.

Las transacciones se guardan en un archivo de texto para no
perderlas al cerrar el programa, y al final se genera un reporte.
"""

import os # https://docs.python.org/3/library/os.html

ARCHIVO_DATOS = "transacciones.txt"
ARCHIVO_REPORTE = "reporte_financiero.txt"
SEPARADOR = ";"


def es_opcion_valida(tipo_movimiento):
    """Devuelve True si la opcion es 1 o 2, False en caso contrario."""
    return tipo_movimiento == 1 or tipo_movimiento == 2


def es_monto_valido(monto):
    """Devuelve True si el monto es mayor que 0."""
    return monto > 0


def obtener_tipo_movimiento(tipo_movimiento):
    """Convierte el identificador numerico (1 o 2) en el texto del tipo
    de movimiento. Asume que tipo_movimiento ya fue validado
    con es_opcion_valida."""
    if tipo_movimiento == 1:
        return "ingreso"
    return "egreso"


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
    """Devuelve el porcentaje de los ingresos que se conservo como
    ahorro. Devuelve -1 si no hay ingresos registrados (evita dividir
    entre 0)."""
    if not es_monto_valido(total_ingresos):
        return -1
    balance = calcular_balance(total_ingresos, total_egresos)
    return (balance / total_ingresos) * 100


def hay_gasto_excesivo(total_ingresos, total_egresos):
    """Devuelve True si los egresos superan el 80% de los ingresos.
    Si no hay ingresos, se considera gasto excesivo (True) siempre
    que haya egresos registrados."""
    if not es_monto_valido(total_ingresos):
        return total_egresos > 0
    return total_egresos > total_ingresos * 0.8


def registrar_transaccion(tipo_movimiento, monto,
                          total_ingresos, total_egresos):
    """Aplica una transaccion valida a los totales y devuelve los
    nuevos totales como dos variables (total_ingresos, total_egresos).
    Si la opcion no es valida, devuelve los totales sin cambios."""
    if not es_opcion_valida(tipo_movimiento):
        return total_ingresos, total_egresos

    tipo_transaccion = obtener_tipo_movimiento(tipo_movimiento)
    if tipo_transaccion == "ingreso":
        total_ingresos += monto
    else:
        total_egresos += monto

    return total_ingresos, total_egresos


def convertir_monto(texto):
    """Convierte un texto en numero. Acepta formatos como '1,500.50' o '$200'.
    Devuelve -1 si el texto no es un numero valido."""
    limpio = texto.strip().replace("$", "").replace(",", "")
    if limpio.count(".") > 1:
        return -1
    if not limpio.replace(".", "").isdigit():
        return -1
    return float(limpio)


def es_entero(texto):
    """Devuelve True si el texto es un numero entero (para el menu)."""
    return texto.strip().isdigit()


def limpiar_descripcion(texto):
    """Quita espacios repetidos y el separador del archivo, y pone
    la primera letra en mayuscula."""
    texto = texto.replace(SEPARADOR, ",")
    palabras = texto.split()
    texto = " ".join(palabras)
    if texto == "":
        return "Sin descripcion"
    return texto.capitalize()


def es_descripcion_valida(texto):
    """Devuelve True si la descripcion tiene maximo 40 caracteres y al
    menos una letra. Una descripcion vacia tambien es valida."""
    texto = texto.strip()
    if len(texto) > 40:
        return False
    if texto == "":
        return True
    for caracter in texto:
        if caracter.isalpha():
            return True
    return False


def formatear_moneda(cantidad):
    """Devuelve el monto como cadena con formato de moneda: $1,234.50"""
    if cantidad < 0:
        return f"-${abs(cantidad):,.2f}"
    return f"${cantidad:,.2f}"


def transaccion_a_linea(tipo, monto, descripcion):
    """Convierte una transaccion en una linea de texto para el archivo."""
    return tipo + SEPARADOR + str(monto) + SEPARADOR + descripcion


def separar_linea(linea):
    """Separa una linea del archivo en sus partes.
    Devuelve (tipo, monto, descripcion) o None si la linea esta mal formada."""
    partes = linea.strip().split(SEPARADOR)
    if len(partes) != 3:
        return None
    tipo = partes[0].lower()
    monto = convertir_monto(partes[1])
    if (tipo != "ingreso" and tipo != "egreso") or monto == -1:
        return None
    return tipo, monto, partes[2]


def cargar_transacciones():
    """Lee el archivo de transacciones guardadas y devuelve la lista
    de transacciones (tuplas). Si el archivo no existe, devuelve []."""
    transacciones = []
    if not os.path.exists(ARCHIVO_DATOS):
        return transacciones

    with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            datos = separar_linea(linea)
            if datos is not None:
                transacciones.append(datos)
    return transacciones


def guardar_transaccion(tipo, monto, descripcion):
    """Agrega una transaccion al final del archivo de datos."""
    with open(ARCHIVO_DATOS, "a", encoding="utf-8") as archivo:
        archivo.write(transaccion_a_linea(tipo, monto, descripcion) + "\n")


def borrar_historial():
    """Borra todas las transacciones guardadas."""
    with open(ARCHIVO_DATOS, "w", encoding="utf-8"):
        pass


def exportar_reporte(transacciones, total_ingresos, total_egresos):
    """Escribe el resumen financiero en un archivo de texto."""
    balance = calcular_balance(total_ingresos, total_egresos)
    porcentaje = porcentaje_ahorro(total_ingresos, total_egresos)

    with open(ARCHIVO_REPORTE, "w", encoding="utf-8") as archivo:
        archivo.write("=" * 50 + "\n")
        archivo.write("RESUMEN FINANCIERO".center(50) + "\n")
        archivo.write("=" * 50 + "\n\n")

        archivo.write(f"{'TIPO':<10}{'MONTO':>14}   DESCRIPCION\n")
        archivo.write("-" * 50 + "\n")
        for tipo, monto, descripcion in transacciones:
            monto_texto = formatear_moneda(monto)
            archivo.write(f"{tipo.upper():<10}{monto_texto:>14}   "
                          f"{descripcion}\n")

        archivo.write("-" * 50 + "\n")
        texto_ingresos = formatear_moneda(total_ingresos)
        texto_egresos = formatear_moneda(total_egresos)
        archivo.write(f"Total de ingresos: {texto_ingresos}\n")
        archivo.write(f"Total de egresos:  {texto_egresos}\n")
        archivo.write(f"Balance:           {formatear_moneda(balance)}\n")
        archivo.write(f"Situacion:         {determinar_situacion(balance)}\n")
        if porcentaje == -1:
            archivo.write("Porcentaje ahorrado: no se registraron ingresos.\n")
        else:
            archivo.write(f"Porcentaje ahorrado: {porcentaje:.1f}%\n")
        if hay_gasto_excesivo(total_ingresos, total_egresos):
            archivo.write("Alerta: tus egresos son muy altos "
                          "respecto a tus ingresos.\n")



def pedir_monto():
    """Pide el monto y lo vuelve a pedir mientras no sea un numero
    mayor que 0."""
    monto = convertir_monto(input("Ingrese el monto de su transacción: "))

    while not es_monto_valido(monto):
        print("El monto debe ser un numero mayor a 0. Intente de nuevo.")
        monto = convertir_monto(input("Ingrese el monto de su transacción: "))

    return monto


def pedir_opcion():
    """Muestra el menu y vuelve a pedir la opcion mientras no sea 1 o 2."""
    print("1. Mi transacción es un ingreso")
    print("2. Mi transacción es un egreso")
    texto = input("Ingrese el numero de la opcion (1/2): ")

    while not es_entero(texto) or not es_opcion_valida(int(texto)):
        print("Opcion no valida. Escriba 1 (Ingreso) o 2 (Egreso).")
        texto = input("Ingrese el numero de la opcion (1/2): ")

    return int(texto)


def pedir_descripcion():
    """Pide una descripcion y la vuelve a pedir mientras no sea valida."""
    texto = input("Descripcion (opcional, max. 40 caracteres): ")

    while not es_descripcion_valida(texto):
        print("Descripcion no valida. "
              "Maximo 40 caracteres y al menos una letra.")
        texto = input("Descripcion (opcional, max. 40 caracteres): ")

    return limpiar_descripcion(texto)


def pedir_si_no(pregunta):
    """Hace una pregunta de si/no y la repite mientras la respuesta
    no sea valida."""
    respuesta = input(pregunta + " (si/no): ").strip().lower()

    while respuesta != "si" and respuesta != "no":
        print("Respuesta no valida. Escriba si o no.")
        respuesta = input(pregunta + " (si/no): ").strip().lower()

    return respuesta


def main():
    """Ejecuta el registro de transacciones y muestra el resumen."""
    total_ingresos = 0
    total_egresos = 0
    num_ingresos = 0
    num_egresos = 0

    transacciones = cargar_transacciones()
    if len(transacciones) > 0:
        print(f"Se encontraron {len(transacciones)} transacciones guardadas.")
        if pedir_si_no("Desea conservarlas?") == "no":
            borrar_historial()
            transacciones = []

    for tipo, monto, descripcion in transacciones:
        if tipo == "ingreso":
            total_ingresos, total_egresos = registrar_transaccion(
                1, monto, total_ingresos, total_egresos)
            num_ingresos += 1
        else:
            total_ingresos, total_egresos = registrar_transaccion(
                2, monto, total_ingresos, total_egresos)
            num_egresos += 1

    continuar = "si"
    while continuar == "si":
        monto = pedir_monto()
        tipo_movimiento = pedir_opcion()
        descripcion = pedir_descripcion()

        total_ingresos, total_egresos = registrar_transaccion(
            tipo_movimiento, monto, total_ingresos, total_egresos
        )

        tipo_texto = obtener_tipo_movimiento(tipo_movimiento)
        if tipo_texto == "ingreso":
            num_ingresos += 1
        else:
            num_egresos += 1

        transacciones.append((tipo_texto, monto, descripcion))
        guardar_transaccion(tipo_texto, monto, descripcion)
        monto_texto = formatear_moneda(monto)
        print(f"Se registro un {tipo_texto} de {monto_texto} "
              f"({descripcion}).")

        continuar = pedir_si_no("Desea registrar otra transaccion?")

    balance = calcular_balance(total_ingresos, total_egresos)
    situacion = determinar_situacion(balance)
    porcentaje = porcentaje_ahorro(total_ingresos, total_egresos)
    alerta_gasto = hay_gasto_excesivo(total_ingresos, total_egresos)

    print("\n--- RESUMEN FINANCIERO ---")
    print(f"Ingresos registrados: {num_ingresos}")
    print(f"Egresos registrados: {num_egresos}")
    print(f"Total de ingresos: {formatear_moneda(total_ingresos)}")
    print(f"Total de egresos: {formatear_moneda(total_egresos)}")
    print(f"Balance: {formatear_moneda(balance)}")
    print(f"Situacion financiera: {situacion}")

    if porcentaje == -1:
        print("Porcentaje ahorrado: no se registraron ingresos.")
    else:
        print(f"Porcentaje ahorrado: {porcentaje:.1f}%")

    if alerta_gasto:
        print("Alerta: tus egresos son muy altos respecto a tus ingresos.")

    exportar_reporte(transacciones, total_ingresos, total_egresos)
    print(f"\nReporte guardado en '{ARCHIVO_REPORTE}'.")


if __name__ == "__main__":
    main()
