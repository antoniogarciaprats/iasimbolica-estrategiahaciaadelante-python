
"""
Problema que resuelve: aplica una regla sencilla de finanzas
personales antes de comprar un artículo en oferta, para enfriar el
impulso si falta colchón de emergencia o no responde a una necesidad.
"""

REGLAS = [
    ("CO1", {"gasto_no_previsto", "objeto_no_esencial"}, "compra_por_impulso"),
    ("CO2", {"compra_por_impulso", "precio_en_oferta"}, "sesgo_de_urgencia"),
    ("CO3", {"sesgo_de_urgencia", "sin_ahorro_emergencia"}, "aplazar_decision_72_horas"),
    ("CO4", {"aplazar_decision_72_horas"}, "buscar_alternativa_segunda_mano"),
    ("CO5", {"gasto_necesario", "presupuesto_disponible"}, "autorizar_compra_comparando_precios"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Evalúa una decisión de compra según reglas de ahorro."""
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
    compra = {
        "precio_en_oferta",
        "gasto_no_previsto",
        "objeto_no_esencial",
        "sin_ahorro_emergencia",
    }
    resultado, auditoria = encadenamiento_adelante(compra, REGLAS)
    print("Conclusión personal:", sorted(resultado - compra))
    for paso in auditoria:
        print(paso)