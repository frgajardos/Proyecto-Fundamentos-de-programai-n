"""Programa de finanzas personales.

Registra transacciones de tipo ingreso o egreso y calcula
el balance financiero del periodo registrado."""


"""Devuelve True si la opcion es 1 o 2, False en caso contrario."""
def es_opcion_valida(tipo_movimiento):
    return tipo_movimiento == 1 or tipo_movimiento == 2

"""Devuelve True si el monto es mayor que 0."""
def es_monto_valido(monto):
    return monto > 0

"""Convierte el identificador numerico (1 o 2) en el texto del tipo
    de movimiento. Asume que tipo_movimiento ya fue validado con es_opcion_valida."""
def obtener_tipo_movimiento(tipo_movimiento):
    if tipo_movimiento == 1:
        return "ingreso"
    return "egreso"

    """Calcula el balance a partir de los ingresos y egresos totales."""
def calcular_balance(total_ingresos, total_egresos):
    return total_ingresos - total_egresos


"""Determina la situacion financiera segun el balance calculado."""
def determinar_situacion(balance):
    if balance > 1000:
        return "Ahorro solido"
    elif balance >= 0:
        return "Ahorro"
    elif balance >= -500:
        return "Alerta"
    else:
        return "Deficit"

"""Devuelve el porcentaje de los ingresos que se conservo como
    ahorro. Devuelve -1 si no hay ingresos registrados (evita dividir
    entre 0)."""
def porcentaje_ahorro(total_ingresos, total_egresos):
    
    if not es_monto_valido(total_ingresos):
        return -1
    balance = calcular_balance(total_ingresos, total_egresos)
    return (balance / total_ingresos) * 100


"""Devuelve True si los egresos superan el 80% de los ingresos.
    Si no hay ingresos, se considera gasto excesivo (True) siempre
    que haya egresos registrados."""
def hay_gasto_excesivo(total_ingresos, total_egresos):
    if not es_monto_valido(total_ingresos):
        return total_egresos > 0
    return total_egresos > total_ingresos * 0.8

"""Aplica una transaccion valida a los totales y devuelve los
    nuevos totales como como dos variables (total_ingresos, total_egresos).
    Si la opcion no es valida, devuelve los totales sin cambios."""
def registrar_transaccion(tipo_movimiento, monto, total_ingresos, total_egresos):
    if not es_opcion_valida(tipo_movimiento):
        return total_ingresos, total_egresos

    tipo_transaccion = obtener_tipo_movimiento(tipo_movimiento)
    if tipo_transaccion == "ingreso":
        total_ingresos += monto
    else:
        total_egresos += monto

    return total_ingresos, total_egresos

"""Pide el monto y lo vuelve a pedir mientras no sea mayor que 0."""
def pedir_monto():
    monto = float(input("Ingrese el monto de su transacción: "))

    while not es_monto_valido(monto):
        print("El monto debe ser mayor a 0. Intente de nuevo.")
        monto = float(input("Ingrese el monto de su transacción: "))

    return monto

"""Muestra el menu y vuelve a pedir la opcion mientras no sea 1 o 2."""
def pedir_opcion():
    print("1. Mi transacción es un ingreso")
    print("2. Mi transacción es un egreso")
    tipo_movimiento = int(input("Ingrese el numero de la opcion (1/2): "))

    while not es_opcion_valida(tipo_movimiento):
        print("Opcion no valida. Escriba 1 (Ingreso) o 2 (Egreso).")
        tipo_movimiento = int(input("Ingrese el numero de la opcion (1/2): "))

    return tipo_movimiento

"""Pregunta si se desea continuar y repite la pregunta mientras la
    respuesta no sea 'si' o 'no'."""
def pedir_continuar():
    respuesta = input(
        "Desea registrar otra transaccion? (si/no): "
    ).strip().lower()

    while respuesta != "si" and respuesta != "no":
        print("Respuesta no valida. Escriba si o no.")
        respuesta = input(
            "Desea registrar otra transaccion? (si/no): "
        ).strip().lower()

    return respuesta

"""Ejecuta el registro de transacciones y muestra el resumen."""
def main():
    total_ingresos = 0
    total_egresos = 0
    num_ingresos = 0
    num_egresos = 0
    continuar = "si"

    while continuar == "si":
        monto = pedir_monto()
        tipo_movimiento = pedir_opcion()

        total_ingresos, total_egresos = registrar_transaccion(
            tipo_movimiento, monto, total_ingresos, total_egresos
        )

        tipo_movimiento = obtener_tipo_movimiento(tipo_movimiento)
        if tipo_movimiento == "ingreso":
            num_ingresos += 1
        else:
            num_egresos += 1
        print(f"Se registro un {tipo_movimiento} de {monto}.")

        continuar = pedir_continuar()

    balance = calcular_balance(total_ingresos, total_egresos)
    situacion = determinar_situacion(balance)
    porcentaje = porcentaje_ahorro(total_ingresos, total_egresos)
    alerta_gasto = hay_gasto_excesivo(total_ingresos, total_egresos)

    print("\n--- RESUMEN FINANCIERO ---")
    print(f"Ingresos registrados: {num_ingresos}")
    print(f"Egresos registrados: {num_egresos}")
    print(f"Total de ingresos: {total_ingresos}")
    print(f"Total de egresos: {total_egresos}")
    print(f"Balance: {balance}")
    print(f"Situacion financiera: {situacion}")

    if porcentaje == -1:
        print("Porcentaje ahorrado: no se registraron ingresos.")
    else:
        print(f"Porcentaje ahorrado: {porcentaje:.1f}%")

    if alerta_gasto:
        print("Alerta: tus egresos son muy altos respecto a tus ingresos.")


if __name__ == "__main__":
    main()
