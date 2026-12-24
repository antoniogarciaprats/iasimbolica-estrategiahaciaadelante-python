
"""
Problema que resuelve: detecta señales de inconsistencia o cambios
relevantes en la contabilidad de un cliente y frena el envío del
borrador hasta revisar los datos en una reunión.
"""

REGLAS = [
    ("AF1", {"salto_brusco_facturacion", "datos_incompletos"}, "posible_error_registro_ingresos"),
    (
        "AF2",
        {"operaciones_extranjero", "datos_incompletos"},
        "revisar_encuadre_fiscal_internacional",
    ),
    ("AF3", {"nuevo_empleado_alta", "salto_brusco_facturacion"}, "recalcular_prevision_tesoreria"),
    (
        "AF4",
        {"posible_error_registro_ingresos", "revisar_encuadre_fiscal_internacional"},
        "convocar_reunion_revision_cliente",
    ),
    ("AF5", {"convocar_reunion_revision_cliente"}, "pausar_presentacion_borrador"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Detecta alertas contables y propone revisiones antes del cierre."""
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
    cliente = {
        "salto_brusco_facturacion",
        "nuevo_empleado_alta",
        "operaciones_extranjero",
        "datos_incompletos",
    }
    resultado, auditoria = encadenamiento_adelante(cliente, REGLAS)
    print("Alertas detectadas:", sorted(resultado - cliente))
    for paso in auditoria:
        print(paso)