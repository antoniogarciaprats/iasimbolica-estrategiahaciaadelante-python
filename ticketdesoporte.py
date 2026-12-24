
"""
Problema que resuelve: clasifica incidencias de soporte técnico según
su impacto, el tipo de contrato y el horario, y determina si conviene
activar el protocolo de guardia y el canal directo con el cliente.
"""

REGLAS = [
    ("T1", {"sistema_caido", "varios_usuarios_afectados"}, "incidencia_critica"),
    ("T2", {"incidencia_critica", "cliente_contrato_premium"}, "activar_sla_urgente"),
    ("T3", {"activar_sla_urgente", "fuera_de_horario"}, "avisar_guardia_nocturna"),
    ("T4", {"activar_sla_urgente"}, "abrir_canal_directo_cliente"),
    ("T5", {"duda_facturacion", "cliente_estandar"}, "asignar_cola_administracion"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Aplica reglas hasta agotar deducciones nuevas y guarda la traza."""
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
    caso = {
        "sistema_caido",
        "cliente_contrato_premium",
        "fuera_de_horario",
        "varios_usuarios_afectados",
    }
    resultado, auditoria = encadenamiento_adelante(caso, REGLAS)
    print("Acciones deducidas:", sorted(resultado - caso))
    for paso in auditoria:
        print(paso)
