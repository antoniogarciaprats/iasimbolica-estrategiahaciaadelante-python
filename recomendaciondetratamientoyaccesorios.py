
"""
Problema que resuelve: guía al dependiente para aconsejar el protector
de pintura adecuado y sus complementos según el material, la ubicación
y la exposición ambiental.
"""

REGLAS = [
    ("FE1", {"puerta_exterior", "humedad_zona_costera"}, "ambiente_agresivo_salino"),
    ("FE2", {"ambiente_agresivo_salino", "superficie_madera"}, "necesita_proteccion_intemperie"),
    (
        "FE3",
        {"necesita_proteccion_intemperie", "acabado_transparente"},
        "recomendar_lasur_poro_abierto",
    ),
    ("FE4", {"recomendar_lasur_poro_abierto"}, "ofrecer_imprimacion_fungicida_y_brocha"),
    (
        "FE5",
        {"ambiente_agresivo_salino", "superficie_metal"},
        "recomendar_esmalte_antioxido_marino",
    ),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Propone productos compatibles y accesorios de aplicación."""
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
    consulta = {
        "puerta_exterior",
        "humedad_zona_costera",
        "superficie_madera",
        "acabado_transparente",
    }
    resultado, auditoria = encadenamiento_adelante(consulta, REGLAS)
    print("Recomendación en mostrador:", sorted(resultado - consulta))
    for paso in auditoria:
        print(paso)