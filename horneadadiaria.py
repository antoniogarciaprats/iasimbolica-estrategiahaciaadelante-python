
"""
Problema que resuelve: adapta la producción del día y el refuerzo en
mostrador según el calendario, la meteorología, los eventos cercanos y
la disponibilidad de materia prima, para reducir mermas y colas.
"""

REGLAS = [
    ("PA1", {"fin_de_semana", "buen_tiempo"}, "afluencia_alta_esperada"),
    ("PA2", {"afluencia_alta_esperada", "evento_cerca"}, "pico_demanda_extraordinario"),
    ("PA3", {"pico_demanda_extraordinario", "harina_stock_alto"}, "aumentar_horneada_manana"),
    ("PA4", {"aumentar_horneada_manana"}, "reforzar_personal_mostrador"),
    ("PA5", {"lluvia_fuerte", "dia_laborable"}, "reducir_tirada_bolleria"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Sugiere ajustes diarios de producción y turno."""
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
    jornada = {"fin_de_semana", "buen_tiempo", "evento_cerca", "harina_stock_alto"}
    resultado, auditoria = encadenamiento_adelante(jornada, REGLAS)
    print("Plan operativo:", sorted(resultado - jornada))
    for paso in auditoria:
        print(paso)