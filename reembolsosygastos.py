
"""
Problema que resuelve: filtra notas de gastos de empleados antes del
pago, distingue justificantes válidos o parciales y dirige los casos
dudosos hacia validación jerárquica o contabilidad.
"""

REGLAS = [
    ("G1", {"importe_mayor_150", "viaje_comercial"}, "requiere_validacion_jefe"),
    ("G2", {"sin_ticket_fisico", "tiene_extracto_bancario"}, "gasto_justificable_parcial"),
    (
        "G3",
        {"requiere_validacion_jefe", "gasto_justificable_parcial"},
        "enviar_a_contabilidad_con_nota",
    ),
    ("G4", {"enviar_a_contabilidad_con_nota"}, "solicitar_declaracion_responsable"),
    ("G5", {"sin_ticket_fisico", "sin_extracto_bancario"}, "rechazar_reembolso"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Deduce el flujo de aprobación de un gasto y registra cada regla."""
    hechos = set(hechos_iniciales)
    traza: list[str] = []
    hubo_cambios = True

    while hubo_cambios:
        hubo_cambios = False
        for codigo, condiciones, conclusion in reglas:
            if condiciones <= hechos and conclusion not in hechos:
                hechos.add(conclusion)
                traza.append(f"[{codigo}] {sorted(condiciones)} -> {conclusion}")
                hubo_cambios = True

    return hechos, traza


if __name__ == "__main__":
    gasto = {
        "importe_mayor_150",
        "sin_ticket_fisico",
        "viaje_comercial",
        "tiene_extracto_bancario",
    }
    resultado, auditoria = encadenamiento_adelante(gasto, REGLAS)
    print("Decisiones:", sorted(resultado - gasto))
    for paso in auditoria:
        print(paso)