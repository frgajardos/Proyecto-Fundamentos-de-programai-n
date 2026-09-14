"""Programa de finanzas personales.

Registra transacciones de tipo ingreso o egreso y calcula
el balance financiero del periodo registrado.
"""


def obtener_tipo_movimiento(t):
    """Convierte el identificador numerico (1 o 2) en el texto del tipo
    de movimiento. Retorna None si el identificador no es valido."""
    if t == 1:
        return "ingreso"
    elif t == 2:
        return "egreso"
    else:
        return None


def calcular_balance(total_ingresos, total_egresos):
    """Calcula el balance a partir de los ingresos y egresos totales."""
    return total_ingresos - total_egresos


def determinar_situacion(balance):
    """Determina la situacion financiera segun el balance calculado."""
    if balance >= 0:
        return "Ahorro"
    else:
        return "Deficit"


def main():
    """Ejecuta el registro de transacciones y muestra el resumen."""
    total_ingresos = 0
    total_egresos = 0
    continuar = "si"

    while continuar == "si":
        monto = float(input("Ingrese el monto: "))

        print("1. Ingreso")
        print("2. Egreso")
        t = int(input("Ingrese el numero de la opcion (1/2): "))

        tipo_movimiento = obtener_tipo_movimiento(t)

        if tipo_movimiento == "ingreso":
            total_ingresos = total_ingresos + monto
        elif tipo_movimiento == "egreso":
            total_egresos = total_egresos + monto
        else:
            print("Opcion no valida. Escriba 1 (Ingreso) o 2 (Egreso).")

        continuar = input(
            "Desea registrar otra transaccion? (si/no): "
        ).strip().lower()

    balance = calcular_balance(total_ingresos, total_egresos)
    situacion = determinar_situacion(balance)

    print("\n--- RESUMEN FINANCIERO ---")
    print(f"Total de ingresos: {total_ingresos}")
    print(f"Total de egresos: {total_egresos}")
    print(f"Balance: {balance}")
    print(f"Situacion financiera: {situacion}")


if __name__ == "__main__":
    main()