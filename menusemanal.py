
"""
Problema que resuelve: aprovecha ingredientes perecederos de la nevera
antes de comprar comida nueva y organiza la preparación por lotes para
ahorrar tiempo y dinero entre semana.
"""

REGLAS = [
    ("ME1", {"verduras_maduras_nevera", "sobras_pollo_asado"}, "aprovechar_para_salteado_o_crema"),
    (
        "ME2",
        {"aprovechar_para_salteado_o_crema", "quiere_ahorrar"},
        "evitar_desperdicio_priorizar_hoy",
    ),
    ("ME3", {"poco_tiempo_laborables", "quiere_ahorrar"}, "organizar_batch_cooking_domingo"),
    (
        "ME4",
        {"evitar_desperdicio_priorizar_hoy", "organizar_batch_cooking_domingo"},
        "comprar_solo_basicos_de_despensa",
    ),
    ("ME5", {"poco_tiempo_laborables"}, "congelar_raciones_individuales"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Planifica comidas y reduce el gasto en supermercado."""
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
    cocina = {
        "poco_tiempo_laborables",
        "verduras_maduras_nevera",
        "sobras_pollo_asado",
        "quiere_ahorrar",
    }
    resultado, auditoria = encadenamiento_adelante(cocina, REGLAS)
    print("Plan doméstico:", sorted(resultado - cocina))
    for paso in auditoria:
        print(paso)
