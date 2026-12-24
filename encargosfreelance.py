
"""
Problema que resuelve: ayuda a decidir si conviene aceptar, recargar o
rechazar un proyecto nuevo según presupuesto, disponibilidad real,
urgencia y nivel de formalización del cliente.
"""

REGLAS = [
    ("F1", {"presupuesto_bajo", "agenda_llena"}, "rentabilidad_insuficiente"),
    ("F2", {"plazo_muy_ajustado", "cliente_sin_contrato"}, "riesgo_impago_o_cambios"),
    (
        "F3",
        {"rentabilidad_insuficiente", "riesgo_impago_o_cambios"},
        "rechazar_encargo_o_recargar",
    ),
    (
        "F4",
        {"rechazar_encargo_o_recargar"},
        "proponer_presupuesto_cerrado_y_anticipo",
    ),
    ("F5", {"cliente_sin_contrato"}, "exigir_hoja_encargo_firmada"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Evalúa la viabilidad de un encargo y justifica la recomendación."""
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
    propuesta = {
        "presupuesto_bajo",
        "plazo_muy_ajustado",
        "cliente_sin_contrato",
        "agenda_llena",
    }
    resultado, auditoria = encadenamiento_adelante(propuesta, REGLAS)
    print("Recomendaciones:", sorted(resultado - propuesta))
    for paso in auditoria:
        print(paso)