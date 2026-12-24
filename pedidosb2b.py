
"""
Motor de reglas empresariales: evaluación automática de pedidos B2B.
Usa encadenamiento hacia adelante y genera una traza auditable.
"""

REGLAS_PEDIDO = [
    # Regla de nivel 2 ubicada al principio para mostrar el papel del bucle while
    (
        "P1",
        {"revision_financiera", "cliente_estrategico"},
        "priorizar_revision_direccion",
    ),
    (
        "P2",
        {"importe_alto", "pago_aplazado", "historial_retrasos"},
        "revision_financiera",
    ),
    (
        "P3",
        {"importe_alto", "cliente_recurrente"},
        "cliente_estrategico",
    ),
    (
        "P4",
        {"revision_financiera"},
        "retener_envio_almacen",
    ),
    (
        "P5",
        {"cliente_estrategico", "stock_confirmado"},
        "reservar_mercancia_48h",
    ),
    (
        "P6",
        {"retener_envio_almacen", "reservar_mercancia_48h"},
        "notificar_comercial_asignado",
    ),
]


def evaluar_pedido(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Deduce acciones empresariales y registra la cadena de decisiones."""
    hechos = set(hechos_iniciales)
    traza: list[str] = []
    hubo_cambios = True

    while hubo_cambios:
        hubo_cambios = False
        for codigo, condiciones, conclusion in reglas:
            if condiciones <= hechos and conclusion not in hechos:
                hechos.add(conclusion)
                justificacion = ", ".join(sorted(condiciones))
                traza.append(
                    f"[{codigo}] {justificacion} -> {conclusion}"
                )
                hubo_cambios = True

    return hechos, traza


if __name__ == "__main__":
    pedido_actual = {
        "importe_alto",
        "pago_aplazado",
        "historial_retrasos",
        "cliente_recurrente",
        "stock_confirmado",
    }

    hechos_finales, auditoria = evaluar_pedido(pedido_actual, REGLAS_PEDIDO)
    nuevos = hechos_finales - pedido_actual

    print("Decisiones y hechos deducidos:")
    for elemento in sorted(nuevos):
        print(f"- {elemento}")

    print("\nTraza de auditoría:")
    for linea in auditoria:
        print(linea)