"""
Problema que resuelve: descarta si un corte de internet afecta a toda
la vivienda o solo a una zona con mala señal, y orienta la primera
comprobación antes de llamar al soporte de la operadora.
"""

REGLAS = [
    (
        "WF1",
        {"falla_en_un_solo_dispositivo", "otros_dispositivos_navegan"},
        "router_y_linea_operativos",
    ),
    ("WF2", {"lejos_del_router", "paredes_gruesas"}, "atenuacion_alta_de_senal"),
    ("WF3", {"router_y_linea_operativos", "atenuacion_alta_de_senal"}, "problema_de_cobertura_local"),
    ("WF4", {"problema_de_cobertura_local"}, "probar_banda_24ghz_o_repetidor"),
    ("WF5", {"falla_en_todos_los_dispositivos", "luz_roja_en_router"}, "avisar_averia_a_operadora"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Diagnostica causas habituales de mala conexión en casa."""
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
    sintomas = {
        "falla_en_un_solo_dispositivo",
        "otros_dispositivos_navegan",
        "lejos_del_router",
        "paredes_gruesas",
    }
    resultado, auditoria = encadenamiento_adelante(sintomas, REGLAS)
    print("Diagnóstico doméstico:", sorted(resultado - sintomas))
    for paso in auditoria:
        print(paso)