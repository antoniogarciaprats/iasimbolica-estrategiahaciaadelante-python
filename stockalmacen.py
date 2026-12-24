
"""
Problema que resuelve: detecta riesgos de rotura de stock al combinar
niveles de inventario, velocidad de venta y retrasos de proveedores, y
propone órdenes urgentes o búsqueda de alternativas.
"""

REGLAS = [
    ("S1", {"stock_bajo_minimo", "alta_rotacion"}, "riesgo_rotura_stock"),
    ("S2", {"riesgo_rotura_stock", "proveedor_retrasado"}, "prioridad_compra_urgente"),
    (
        "S3",
        {"prioridad_compra_urgente", "sin_pedido_en_curso"},
        "emitir_orden_compra_hoy",
    ),
    ("S4", {"prioridad_compra_urgente"}, "contactar_proveedor_alternativo"),
    ("S5", {"stock_bajo_minimo", "baja_rotacion"}, "incluir_en_pedido_mensual"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Evalúa alertas de almacén y devuelve acciones con su traza."""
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
    articulo = {
        "stock_bajo_minimo",
        "alta_rotacion",
        "proveedor_retrasado",
        "sin_pedido_en_curso",
    }
    resultado, auditoria = encadenamiento_adelante(articulo, REGLAS)
    print("Alertas y acciones:", sorted(resultado - articulo))
    for paso in auditoria:
        print(paso)
