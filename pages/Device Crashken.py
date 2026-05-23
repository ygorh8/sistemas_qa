import streamlit as st
import requests
import time
from pathlib import Path

from utils.ui import aplicar_tema, cabecalho_pagina

COOLDOWN_SECONDS = 90


def ler_variavel_local(nome):
    env_file = Path(".env.local")

    if not env_file.exists():
        return None

    for linha in env_file.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()

        if not linha or linha.startswith("#") or "=" not in linha:
            continue

        chave, conteudo = linha.split("=", 1)

        if chave.strip() == nome:
            return conteudo.strip().strip('"').strip("'")

    return None


API_KEY = ler_variavel_local("CRASHKEN_API_KEY")


@st.cache_data(ttl=30)
def get_devices():
    if not API_KEY:
        return []

    url = "https://vivo.crashken.com/api/device/listTeamDevices"

    payload = {
        "apiKey": API_KEY
    }

    try:
        response = requests.post(url, json=payload, timeout=20)

        if response.status_code != 200:
            return []

        data = response.json()


        devices = []

        for d in data:
            devices.append({
                "id": d.get("_id"),
                "name": d.get("alias")
            })

        return devices

    except Exception as e:
        st.error(f"Erro ao buscar devices: {e}")
        return []


def restart_device(device_id):
    if not API_KEY:
        raise RuntimeError("CRASHKEN_API_KEY nao encontrada.")

    url = "https://vivo.crashken.com/admin/actions/reboot-device"
    payload = {
        "apiKey": API_KEY,
        "deviceId": device_id
    }
    return requests.post(url, json=payload, timeout=20)


def reset_queue(device_id):
    if not API_KEY:
        raise RuntimeError("CRASHKEN_API_KEY nao encontrada.")

    url = f"https://vivo.crashken.com/api/mobile/wd/hub/connection/{API_KEY}/{device_id}"
    return requests.delete(url, timeout=20)


if "cooldowns" not in st.session_state:
    st.session_state.cooldowns = {}

st.set_page_config(page_title="Devices", layout="wide")
aplicar_tema()
cabecalho_pagina(
    "Devices",
    "Controle rapido para localizar devices, resetar filas e acompanhar reinicios.",
    "Operacao",
)


def cooldown_restante(device_id):
    cooldown_end = st.session_state.cooldowns.get(device_id, 0)
    return max(0, int(cooldown_end - time.time()))


def marcar_reinicio(device_id):
    st.session_state.cooldowns[device_id] = time.time() + COOLDOWN_SECONDS


toolbar_1, toolbar_2 = st.columns([3, 1])
with toolbar_1:
    search = st.text_input(
        "Buscar device",
        placeholder="Buscar por nome do device",
        label_visibility="collapsed",
    )
with toolbar_2:
    if st.button("Atualizar lista", use_container_width=True):
        get_devices.clear()
        st.rerun()

devices = get_devices()

if not API_KEY:
    st.warning("CRASHKEN_API_KEY nao encontrada no .env.local.")

query = search.strip().lower()
filtered_devices = [
    d for d in devices
    if d.get("name") and query in d["name"].lower()
]

ready_devices = sum(cooldown_restante(device["id"]) == 0 for device in filtered_devices)
metric_1, metric_2, metric_3 = st.columns(3)
metric_1.metric("Devices carregados", len(devices))
metric_2.metric("Na busca", len(filtered_devices))
metric_3.metric("Prontos para restart", ready_devices)

st.divider()


@st.fragment(run_every=1)
def render_device_grid(device_list):
    if not device_list:
        st.info("Nenhum device encontrado para esse filtro.")
        return

    cols = st.columns(4, gap="medium")

    for index, device in enumerate(device_list):
        with cols[index % 4]:
            with st.container(border=True):
                device_id = device["id"]
                remaining = cooldown_restante(device_id)
                is_disabled = remaining > 0

                st.subheader(device["name"])

                if is_disabled:
                    progress = min(1.0, max(0.0, (COOLDOWN_SECONDS - remaining) / COOLDOWN_SECONDS))
                    st.markdown(
                        f'<span class="qa-device-state busy">Reiniciando: {remaining}s</span>',
                        unsafe_allow_html=True,
                    )
                    st.progress(progress)
                else:
                    st.markdown(
                        '<span class="qa-device-state ready">Pronto</span>',
                        unsafe_allow_html=True,
                    )

                reset_col, restart_col = st.columns(2)

                with reset_col:
                    if st.button("Reset", key=f"reset_{device_id}", use_container_width=True):
                        response = reset_queue(device_id)
                        if response.status_code in [200, 204]:
                            st.success("Fila resetada.")
                        else:
                            st.error("Falha no reset.")

                with restart_col:
                    if st.button(
                        "Restart",
                        key=f"restart_{device_id}",
                        disabled=is_disabled,
                        use_container_width=True,
                    ):
                        response = restart_device(device_id)

                        if response.status_code == 200:
                            marcar_reinicio(device_id)
                            st.rerun()
                        else:
                            st.error("Falha no restart.")


render_device_grid(filtered_devices)
