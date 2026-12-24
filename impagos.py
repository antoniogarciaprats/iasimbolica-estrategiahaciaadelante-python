
"""
Problema que resuelve: ordena la respuesta ante una factura sin cobrar
según los días de retraso, la relación previa con el cliente y la
relevancia del importe, para cuidar la tesorería sin dañar el trato.
"""

REGLAS = [
    ("I1", {"factura_vencida_30d", "sin_respuesta_correo"}, "mora_confirmada_nivel_1"),
    (
        "I2",
        {"mora_confirmada_nivel_1", "cliente_recurrente"},
        "llamada_amable_antes_de_reclamar",
    ),
    (
        "I3",
        {"llamada_amable_antes_de_reclamar", "importe_relevante"},
        "pausar_nuevas_entregas",
    ),
    ("I4", {"pausar_nuevas_entregas"}, "ofrecer_pago_fraccionado"),
    ("I5", {"factura_vencida_60d", "sin_respuesta_correo"}, "preparar_burofax_reclamacion"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Determina los pasos de cobro según la situación de la factura."""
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
    factura = {
        "factura_vencida_30d",
        "sin_respuesta_correo",
        "cliente_recurrente",
        "importe_relevante",
    }
    resultado, auditoria = encadenamiento_adelante(factura, REGLAS)
    print("Pasos sugeridos:", sorted(resultado - factura))
    for paso in auditoria:
        print(paso)