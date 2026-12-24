
"""
Problema que resuelve: identifica de forma preliminar si una reforma
doméstica implica posibles elementos estructurales y recuerda qué
estudios técnicos o trámites conviene prever antes de comenzar.
"""

REGLAS = [
    ("AR1", {"tira_tabique", "posible_muro_carga"}, "intervencion_estructural"),
    ("AR2", {"intervencion_estructural", "edificio_antiguo"}, "exigir_estudio_tecnico_previo"),
    ("AR3", {"exigir_estudio_tecnico_previo", "en_comunidad_vecinos"}, "avisar_junta_comunidad"),
    ("AR4", {"intervencion_estructural"}, "no_iniciar_obra_sin_proyecto"),
    (
        "AR5",
        {"avisar_junta_comunidad", "no_iniciar_obra_sin_proyecto"},
        "tramitar_licencia_obra_mayor",
    ),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Evalúa alertas técnicas y trámites previos de una reforma."""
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
    reforma = {
        "tira_tabique",
        "posible_muro_carga",
        "edificio_antiguo",
        "en_comunidad_vecinos",
    }
    resultado, auditoria = encadenamiento_adelante(reforma, REGLAS)
    print("Requisitos previos:", sorted(resultado - reforma))
    for paso in auditoria:
        print(paso)