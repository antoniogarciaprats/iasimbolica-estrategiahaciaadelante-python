
"""
Problema que resuelve: verifica riesgos básicos de ciberseguridad
durante la incorporación de un nuevo empleado y frena accesos sensibles
si faltan controles como el doble factor o el cifrado del equipo.
"""

REGLAS = [
    ("O1", {"puesto_remoto", "equipo_propio"}, "politica_byod_activa"),
    ("O2", {"acceso_datos_clientes", "sin_doble_factor"}, "brecha_seguridad_critica"),
    ("O3", {"brecha_seguridad_critica"}, "bloquear_alta_en_crm"),
    ("O4", {"politica_byod_activa", "acceso_datos_clientes"}, "exigir_vpn_y_cifrado"),
    ("O5", {"bloquear_alta_en_crm", "exigir_vpn_y_cifrado"}, "programar_revision_it"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Comprueba requisitos de alta y emite medidas de seguridad."""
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
    alta = {
        "puesto_remoto",
        "acceso_datos_clientes",
        "equipo_propio",
        "sin_doble_factor",
    }
    resultado, auditoria = encadenamiento_adelante(alta, REGLAS)
    print("Controles exigidos:", sorted(resultado - alta))
    for paso in auditoria:
        print(paso)