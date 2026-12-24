
"""
Problema que resuelve: clasifica tickets y justificantes antes de
enviarlos a la gestoría, detecta falta de factura completa y prepara
una revisión ordenada (el criterio fiscal final depende de la
normativa vigente y del asesor).
"""

REGLAS = [
    ("Q1", {"solo_ticket_sin_datos", "relacionado_con_actividad"}, "revisar_deducibilidad_iva"),
    (
        "Q2",
        {"revisar_deducibilidad_iva", "proveedor_habitual"},
        "pedir_factura_completa_con_nif",
    ),
    ("Q3", {"pago_con_tarjeta", "relacionado_con_actividad"}, "justificante_bancario_disponible"),
    (
        "Q4",
        {"pedir_factura_completa_con_nif", "justificante_bancario_disponible"},
        "etiquetar_pendiente_para_gestoria",
    ),
    ("Q5", {"solo_ticket_sin_datos", "sin_relacion_actividad"}, "apartar_como_gasto_personal"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Prepara comprobantes de gasto para revisión contable."""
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
    comprobante = {
        "solo_ticket_sin_datos",
        "relacionado_con_actividad",
        "pago_con_tarjeta",
        "proveedor_habitual",
    }
    resultado, auditoria = encadenamiento_adelante(comprobante, REGLAS)
    print("Tareas documentales:", sorted(resultado - comprobante))
    for paso in auditoria:
        print(paso)