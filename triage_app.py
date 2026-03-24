import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Triage - Urgencias", layout="wide")

st.title("Sistema de Triage - Sala de Urgencias")

if "pacientes" not in st.session_state:
    st.session_state.pacientes = []

NIVELES = {
    1: "NIVEL 1 - Inmediato",
    2: "NIVEL 2 - Muy urgente",
    3: "NIVEL 3 - Urgente",
    4: "NIVEL 4 - Poco urgente",
    5: "NIVEL 5 - No urgente",
}

st.header("Registrar Paciente")

with st.form("registro"):
    col1, col2, col3 = st.columns(3)

    with col1:
        nombre = st.text_input("Nombre del paciente")
        edad = st.number_input("Edad", min_value=0, max_value=120, value=30)

    with col2:
        motivo = st.text_area("Motivo de consulta", height=100)
        nivel = st.selectbox(
            "Nivel de triage",
            options=[1, 2, 3, 4, 5],
            format_func=lambda x: NIVELES[x]
        )

    with col3:
        presion = st.text_input("Presion arterial (ej: 120/80)")
        fc = st.number_input("Frecuencia cardiaca (lpm)", min_value=0, max_value=300, value=80)
        temp = st.number_input("Temperatura (C)", min_value=30.0, max_value=45.0, value=36.5, step=0.1)

    submitted = st.form_submit_button("Registrar paciente", use_container_width=True)

    if submitted:
        if nombre and motivo:
            paciente = {
                "ID": len(st.session_state.pacientes) + 1,
                "Nombre": nombre,
                "Edad": edad,
                "Motivo": motivo,
                "Nivel": nivel,
                "Triage": NIVELES[nivel],
                "Presion": presion,
                "FC": fc,
                "Temp": temp,
                "Hora": datetime.now().strftime("%H:%M:%S"),
                "Estado": "En espera"
            }
            st.session_state.pacientes.append(paciente)
            st.success("Paciente " + nombre + " registrado correctamente.")
        else:
            st.error("Por favor completa el nombre y motivo de consulta.")
