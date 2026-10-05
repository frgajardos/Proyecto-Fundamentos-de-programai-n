"""Programa de finanzas personales.

Registra transacciones de tipo ingreso o egreso y calcula
el balance financiero del periodo registrado.
"""

"""Devuelve True si la opcion es 1 o 2, False en caso contrario."""
def es_opcion_valida(t):
    return t == 1 or t == 2

"""Devuelve True si el monto es mayor que 0."""
def es_monto_valido(monto):
    return monto > 0

"""Convierte el identificador numerico (1 o 2) en el texto del tipo
    de movimiento. Asume que t ya fue validado con es_opcion_valida."""
def obtener_tipo_movimiento(t):
    if t == 1:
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
    nuevos totales como tupla (total_ingresos, total_egresos).
    Si la opcion no es valida, devuelve los totales sin cambios."""
def registrar_transaccion(t, monto, total_ingresos, total_egresos):
    if not es_opcion_valida(t):
        return total_ingresos, total_egresos

    tipo_movimiento = obtener_tipo_movimiento(t)
    if tipo_movimiento == "ingreso":
        total_ingresos += monto
    else:
        total_egresos += monto

    return total_ingresos, total_egresos

"""Ejecuta el registro de transacciones y muestra el resumen."""
def main():
    total_ingresos = 0
    total_egresos = 0
    continuar = "si"

    while continuar == "si":
        monto = float(input("Ingrese el monto: "))

        if not es_monto_valido(monto):
            print("El monto debe ser mayor a 0. Intente de nuevo.")
            continuar = input(
                "Desea registrar otra transaccion? (si/no): "
            ).strip().lower()
            continue

        print("1. Ingreso")
        print("2. Egreso")
        t = int(input("Ingrese el numero de la opcion (1/2): "))

        if es_opcion_valida(t):
            total_ingresos, total_egresos = registrar_transaccion(
                t, monto, total_ingresos, total_egresos
            )
        else:
            print("Opcion no valida. Escriba 1 (Ingreso) o 2 (Egreso).")

        continuar = input(
            "Desea registrar otra transaccion? (si/no): "
        ).strip().lower()

    balance = calcular_balance(total_ingresos, total_egresos)
    situacion = determinar_situacion(balance)
    porcentaje = porcentaje_ahorro(total_ingresos, total_egresos)
    alerta_gasto = hay_gasto_excesivo(total_ingresos, total_egresos)

    print("\n--- RESUMEN FINANCIERO ---")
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
