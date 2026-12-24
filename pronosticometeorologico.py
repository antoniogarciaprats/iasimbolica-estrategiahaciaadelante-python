
"""
Problema que resuelve: traduce varios datos del tiempo y del tipo de
desplazamiento en recomendaciones concretas de vestuario para salir de
casa con la equipación adecuada.
"""

REGLAS = [
    ("RO1", {"probabilidad_lluvia_alta", "viento_fuerte"}, "paraguas_no_recomendable"),
    ("RO2", {"paraguas_no_recomendable", "desplazamiento_a_pie"}, "llevar_chubasquero_con_capucha"),
    ("RO3", {"temperatura_baja", "viento_fuerte"}, "sensacion_termica_muy_fria"),
    (
        "RO4",
        {"llevar_chubasquero_con_capucha", "sensacion_termica_muy_fria"},
        "anadir_capa_termica_y_calzado_impermeable",
    ),
    ("RO5", {"probabilidad_lluvia_alta", "viento_suave"}, "llevar_paraguas_plegable"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Sugiere prendas combinando variables del tiempo y el trayecto."""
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
    salida = {
        "probabilidad_lluvia_alta",
        "viento_fuerte",
        "temperatura_baja",
        "desplazamiento_a_pie",
    }
    resultado, auditoria = encadenamiento_adelante(salida, REGLAS)
    print("Ropa sugerida:", sorted(resultado - salida))
    for paso in auditoria:
        print(paso)
