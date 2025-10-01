import streamlit as st

# ==========================
# Hechos iniciales (se seleccionan desde la interfaz)
# ==========================
hechos = set()

# ==========================
# Base de conocimiento (reglas de seguridad ciudadana)
# ==========================
reglas = [
    {"condiciones": {"ruidos_fuertes", "movimiento_extrano"}, "conclusion": "posible_robo"},
    {"condiciones": {"llamadas_anonimas"}, "conclusion": "posible_extorsion"},
    {"condiciones": {"gritos_vecinos"}, "conclusion": "violencia_domestica"},
    {"condiciones": {"personas_armadas"}, "conclusion": "asalto_en_progreso"},
    {"condiciones": {"vehiculo_sospechoso"}, "conclusion": "vigilancia_ilicita"}
]

# ==========================
# Motor de inferencia (Forward Chaining)
# ==========================
def encadenamiento_adelante(hechos_iniciales, reglas):
    hechos = set(hechos_iniciales)  # copia local
    nuevas = True
    conclusiones = set()

    while nuevas:
        nuevas = False
        for regla in reglas:
            if regla["condiciones"].issubset(hechos) and regla["conclusion"] not in hechos:
                hechos.add(regla["conclusion"])
                conclusiones.add(regla["conclusion"])
                nuevas = True
    return conclusiones


# ==========================
# Interfaz en Streamlit
# ==========================
st.title("🚨 Sistema Experto - Seguridad Ciudadana (Forward Chaining)")

st.write("Selecciona los **eventos** observados en la comunidad:")

# Lista de hechos posibles
eventos = ["ruidos_fuertes", "movimiento_extrano", "llamadas_anonimas",
           "gritos_vecinos", "personas_armadas", "vehiculo_sospechoso"]

# Checkbox para cada evento
hechos_seleccionados = []
for e in eventos:
    if st.checkbox(e.replace("_", " ").capitalize()):
        hechos_seleccionados.append(e)

# Botón para ejecutar
if st.button("Analizar situación"):
    if hechos_seleccionados:
        resultados = encadenamiento_adelante(hechos_seleccionados, reglas)
        if resultados:
            st.success("🚔 Posibles incidentes detectados:")
            for r in resultados:
                st.write(f"- {r.replace('_',' ').capitalize()}")
        else:
            st.warning("No se detectó ningún incidente con los eventos dados.")
    else:
        st.error("Selecciona al menos un evento.")
