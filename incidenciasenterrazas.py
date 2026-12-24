
"""
Problema que resuelve: coordina al personal de sala, barra y cocina
cuando una lluvia repentina obliga a reubicar mesas de la terraza con
plantilla reducida.
"""

REGLAS = [
    ("BA1", {"lluvia_repentina", "terraza_llena"}, "evacuar_terraza_urgente"),
    ("BA2", {"evacuar_terraza_urgente", "sala_interior_con_sitio"}, "reubicar_mesas_en_interior"),
    ("BA3", {"reubicar_mesas_en_interior", "solo_un_camarero"}, "cuello_botella_servicio"),
    ("BA4", {"cuello_botella_servicio"}, "cocina_apoya_en_barra"),
    ("BA5", {"cuello_botella_servicio"}, "avisar_demora_a_nuevos_clientes"),
]


def encadenamiento_adelante(
    hechos_iniciales: set[str],
    reglas: list[tuple[str, set[str], str]],
) -> tuple[set[str], list[str]]:
    """Genera el protocolo de respuesta en hora punta."""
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
    situacion = {
        "lluvia_repentina",
        "terraza_llena",
        "sala_interior_con_sitio",
        "solo_un_camarero",
    }
    resultado, auditoria = encadenamiento_adelante(situacion, REGLAS)
    print("Protocolo de sala:", sorted(resultado - situacion))
    for paso in auditoria:
        print(paso)
