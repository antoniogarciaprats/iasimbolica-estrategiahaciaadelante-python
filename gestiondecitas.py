
"""
Problema que resuelve: automatiza la asignación de duración, sala y
trámites de póliza en recepción para una clínica privada, sin realizar
ninguna valoración clínica ni diagnóstica.
"""

REGLAS = [
    ("C1", {"primera_visita", "trae_informe_previo"}, "reservar_sesion_larga_valoracion"),
    ("C2", {"primera_visita", "seguro_medico_privado"}, "comprobar_autorizacion_poliza"),
    ("C3", {"reservar_sesion_larga_valoracion", "lesion_deportiva"}, "asignar_box_readaptacion"),
    (
        "C4",
        {"comprobar_autorizacion_poliza", "asignar_box_readaptacion"},
        "confirmar_cita_por_whatsapp",
    ),
    ("C5", {"primera_visita", "sin_autorizacion_poliza"}, "informar_tarifa_privada"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Organiza citas y gestiones previas de recepción."""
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
    solicitud = {
        "primera_visita",
        "seguro_medico_privado",
        "trae_informe_previo",
        "lesion_deportiva",
    }
    resultado, auditoria = encadenamiento_adelante(solicitud, REGLAS)
    print("Gestión de recepción:", sorted(resultado - solicitud))
    for paso in auditoria:
        print(paso)