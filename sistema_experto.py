
"""
Sistema experto de diagnostico de avería de un PC
Ejemplo de IA simbólica: base de hechos + base de reglas + motor
de inferencia con encadenamiento hacia adelante.
"""

# Cada regla: nombre, conjunto de condiciones, conclusion
REGLAS = [
    ("R1", {"no_enciende", "led_apagado"}, "fallo_alimentacion"),
    ("R2", {"enciende", "pitidos_al_arrancar"}, "fallo_hardware_post"),
    ("R3", {"falta_hardware_post", "pitido_largo_repetido"}, "revisar_memoria_ram"),
    ("R4", {"enciende", "pantalla_negra", "ventiladores_giran"}, "revisar_grafica_o_monitor"),
    ("R5", {"arranca_so", "lentitud_extrema", "disco_100"}, "disco_degradado"),
    ("R6", {"disco_degradado"}, "hacer_copia_de_seguridad_urgente"),
    ("R7", {"fallo_alimentacion"}, "comprobar_fuente_y_cable"),
]

def encadenamiento_adelante(hechos: set[str], reglas: list) -> set[str]:
    """Aplica reglas mientras se puedan deducir hechos nuevos"""
    hechos = set(hechos)            # Hacemos una copia para no modificar el original
    hubo_cambios = True
    paso = 1
    while hubo_cambios:
        hubo_cambios = False
        for nombre, condiciones, conclusion in reglas:
            # Una regla "se dispara" si todas sus condiciones son hechos conocidos
            if condiciones <= hechos and conclusion not in hechos:
                hechos.add(conclusion)
                print (f"Paso {paso}: se dispara {nombre} -> {conclusion}")
                paso += 1
                hubo_cambios = True

    return hechos

if __name__ == "__main__":
    sintomas = {"arranca_so", "lentitud_extrema", "disco_100"}
    print("Hechos iniciales:", sorted(sintomas))
    resultado = encadenamiento_adelante(sintomas, REGLAS)
    print("Hechos deducidos:", sorted(resultado - sintomas))
