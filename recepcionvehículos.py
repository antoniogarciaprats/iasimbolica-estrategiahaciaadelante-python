
"""
Problema que resuelve: prioriza las órdenes de taller al detectar
síntomas ligados a la seguridad del vehículo y avisa al cliente sobre
plazos, presupuesto urgente y riesgos de circulación.
"""

REGLAS = [
    ("TM1", {"ruido_metalico_al_frenar", "pedal_esponjoso"}, "riesgo_sistema_frenos"),
    ("TM2", {"riesgo_sistema_frenos"}, "prioridad_maxima_seguridad"),
    (
        "TM3",
        {"prioridad_maxima_seguridad", "itv_esta_semana"},
        "revisar_discos_pastillas_y_liquido",
    ),
    (
        "TM4",
        {"revisar_discos_pastillas_y_liquido", "cliente_necesita_coche_hoy"},
        "avisar_presupuesto_urgente_y_plazo",
    ),
    (
        "TM5",
        {"riesgo_sistema_frenos", "cliente_necesita_coche_hoy"},
        "desaconsejar_circulacion_sin_reparar",
    ),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Prioriza reparaciones y avisos de seguridad en recepción."""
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
    entrada = {
        "ruido_metalico_al_frenar",
        "pedal_esponjoso",
        "itv_esta_semana",
        "cliente_necesita_coche_hoy",
    }
    resultado, auditoria = encadenamiento_adelante(entrada, REGLAS)
    print("Acciones de taller:", sorted(resultado - entrada))
    for paso in auditoria:
        print(paso)