
"""
Problema que resuelve: avisa cuando la carga de trabajo semanal supera
una capacidad razonable y sugiere acciones para proteger entregas
críticas y liberar tiempo productivo.
"""

REGLAS = [
    ("A1", {"horas_comprometidas_altas", "tres_entregas_misma_semana"}, "riesgo_sobrecarga"),
    ("A2", {"riesgo_sobrecarga", "sin_colchon_imprevistos"}, "bloquear_nuevos_compromisos"),
    (
        "A3",
        {"bloquear_nuevos_compromisos", "reuniones_no_facturables"},
        "posponer_reuniones_no_urgentes",
    ),
    ("A4", {"posponer_reuniones_no_urgentes"}, "renegociar_fecha_entrega_menor"),
    ("A5", {"riesgo_sobrecarga"}, "reservar_bloque_trabajo_profundo"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Detecta saturación semanal y propone medidas de ajuste."""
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
    semana = {
        "horas_comprometidas_altas",
        "tres_entregas_misma_semana",
        "sin_colchon_imprevistos",
        "reuniones_no_facturables",
    }
    resultado, auditoria = encadenamiento_adelante(semana, REGLAS)
    print("Ajustes de agenda:", sorted(resultado - semana))
    for paso in auditoria:
        print(paso)