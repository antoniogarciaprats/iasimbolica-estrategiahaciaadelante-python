
"""
Problema que resuelve: ordena la recepción de una nueva consulta legal
según su urgencia y documentación disponible, para priorizar agenda y
recopilar pruebas antes de la primera reunión.
"""

REGLAS = [
    ("L1", {"despido_reciente", "plazo_proximo_vencer"}, "caso_laboral_urgente"),
    ("L2", {"caso_laboral_urgente", "quiere_cita_hoy"}, "asignar_hueco_preferente_agenda"),
    (
        "L3",
        {"caso_laboral_urgente", "cliente_sin_documentacion"},
        "enviar_lista_documentos_previos",
    ),
    ("L4", {"enviar_lista_documentos_previos"}, "confirmar_fecha_exacta_notificacion"),
    (
        "L5",
        {"asignar_hueco_preferente_agenda", "confirmar_fecha_exacta_notificacion"},
        "abrir_expediente_preliminar",
    ),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Prioriza consultas jurídicas y prepara requisitos de entrada."""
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
        "plazo_proximo_vencer",
        "despido_reciente",
        "cliente_sin_documentacion",
        "quiere_cita_hoy",
    }
    resultado, auditoria = encadenamiento_adelante(consulta, REGLAS)
    print("Protocolo inicial:", sorted(resultado - consulta))
    for paso in auditoria:
        print(paso)