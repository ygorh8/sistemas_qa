import streamlit as st
from utils.ui import aplicar_tema, cabecalho_pagina


st.set_page_config(
    page_title="Home",
    page_icon="QA",
    layout="wide"
)

aplicar_tema()
cabecalho_pagina(
    "Home",
    "Ferramentas para gerar dados de teste e operar devices com menos troca de contexto.",
    "Central interna",
)

col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        st.subheader("Gerador de SQL")
        st.write("Transforme cenarios do caderno de testes em queries prontas para executar.")
        st.markdown("- Padroniza nomes e campos fixos\n- Exibe o cenario formatado\n- Deixa o INSERT pronto para copiar")
        if st.button("Abrir gerador", type="primary", use_container_width=True):
            st.switch_page("pages/Gerador SQL.py")

with col2:
    with st.container(border=True):
        st.subheader("Controle de Devices")
        st.write("Encontre devices, resete filas e acompanhe o tempo de reinicio no front.")
        st.markdown("- Busca rapida\n- Grid compacto\n- Cooldown visivel por device")
        if st.button("Abrir devices", use_container_width=True):
            st.switch_page("pages/Device Crashken.py")

st.caption("Sistema interno de automacao QA.")
