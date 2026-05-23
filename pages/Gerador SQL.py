import json
import os
import time
from pathlib import Path

import requests
import streamlit as st
import streamlit.components.v1 as components

from utils.ui import aplicar_tema, cabecalho_pagina


OPENAI_RESPONSES_URL = "https://api.openai.com/v1/responses"


def ler_variavel_local(nome):
    valor = os.getenv(nome)

    if valor:
        return valor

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


OPENAI_MODEL = ler_variavel_local("OPENAI_MODEL") or "gpt-5.4-mini"


def extrair_texto_response(payload):
    if payload.get("output_text"):
        return payload["output_text"]

    textos = []

    for item in payload.get("output", []):
        for conteudo in item.get("content", []):
            texto = conteudo.get("text")

            if texto:
                textos.append(texto)

    return "\n".join(textos).strip()


def gerar_com_retry(api_key, prompt):
    for tentativa in range(3):
        response = requests.post(
            OPENAI_RESPONSES_URL,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": OPENAI_MODEL,
                "input": prompt,
            },
            timeout=120,
        )

        if response.status_code == 429 and tentativa < 2:
            wait = 10 * (tentativa + 1)
            st.warning(f"Limite atingido. Tentando novamente em {wait}s...")
            time.sleep(wait)
            continue

        response.raise_for_status()
        resultado = extrair_texto_response(response.json())

        if not resultado:
            raise RuntimeError("A API respondeu sem texto para exibir.")

        return resultado


def formatar_cenarios(input_text):
    cenarios = []

    for linha in input_text.splitlines():
        campos = [campo.strip() for campo in linha.split("\t") if campo.strip()]
        campos = [
            campo.replace("Validar direcionamento", "").strip()
            for campo in campos
        ]
        campos = [campo for campo in campos if campo]

        if campos:
            cenarios.append(" > ".join(campos))

    return cenarios


def botao_copiar_sql(sql):
    sql_json = json.dumps(sql)

    components.html(
        f"""
        <button id="copy-sql">Copiar SQL</button>
        <span id="copy-status" aria-live="polite"></span>
        <script>
            const button = document.getElementById("copy-sql");
            const status = document.getElementById("copy-status");
            const sql = {sql_json};

            button.addEventListener("click", async () => {{
                await navigator.clipboard.writeText(sql);
                status.textContent = "SQL copiado.";
                window.setTimeout(() => status.textContent = "", 2200);
            }});
        </script>
        <style>
            body {{
                margin: 0;
                font-family: "Source Sans Pro", sans-serif;
            }}

            button {{
                background: #0f766e;
                border: 1px solid rgba(45, 212, 191, 0.28);
                border-radius: 6px;
                color: #fff;
                cursor: pointer;
                font-size: 14px;
                font-weight: 600;
                min-height: 40px;
                padding: 0 16px;
            }}

            #copy-status {{
                color: #2dd4bf;
                font-size: 14px;
                font-weight: 600;
                margin-left: 12px;
            }}
        </style>
        """,
        height=52,
    )


st.set_page_config(page_title="Gerador SQL", layout="wide")
aplicar_tema()
cabecalho_pagina(
    "Gerador de Query SQL",
    "Cole os cenarios, revise o formato montado e leve o INSERT para o banco.",
    "Caderno de testes",
)

step_1, step_2, step_3 = st.columns(3)
with step_1:
    st.markdown(
        '<div class="qa-step"><strong>Etapa 1</strong><span>Cenarios e numero inicial</span></div>',
        unsafe_allow_html=True,
    )
with step_2:
    st.markdown(
        '<div class="qa-step"><strong>Etapa 2</strong><span>INSERT e cenarios formatados</span></div>',
        unsafe_allow_html=True,
    )
with step_3:
    st.markdown(
        '<div class="qa-step"><strong>Etapa 3</strong><span>Copiar SQL para o banco</span></div>',
        unsafe_allow_html=True,
    )

st.write("")

with st.container(border=True):
    with st.form("gerador_sql"):
        input_text = st.text_area(
            "Cenarios",
            height=280,
            placeholder="Cole os cenarios separados por TAB.",
        )
        inicio = st.number_input(
            "Numero inicial (BXXX)",
            min_value=1,
            value=300,
            step=1,
        )
        gerar = st.form_submit_button("Gerar SQL", type="primary", use_container_width=True)

if gerar:
    if not input_text.strip():
        st.warning("Cole os cenarios antes de gerar.")
    else:
        api_key = ler_variavel_local("OPENAI_API_KEY")

        if not api_key:
            st.error("OPENAI_API_KEY nao encontrada no ambiente local.")
        else:
            prompt = f"""
Quero que você gere queries SQL de INSERT seguindo EXATAMENTE o padrão abaixo.

REGRAS CRÍTICAS (NÃO PODE DESCUMPRIR):
- NÃO resuma textos
- NÃO altere nomes
- NÃO interprete
- NÃO crie variações
- COPIE exatamente os textos fornecidos, apenas organizando no formato SQL

Tabela: caderno_testes  
Colunas: (nome_teste, entrypoint, funcionalidade, resultado_esperado, cenario, status_automacao, plataforma, tipo_massa, nome_exibicao)

REGRAS:

1. nome_teste:
- Formato: BXXX_nome_em_snake_case
- Deve usar entrypoint + funcionalidade (exatamente como escrito)
- Converter para minúsculo e substituir espaços por "_"

2. entrypoint:
- É SEMPRE o primeiro campo do cenário (antes do TAB)

3. funcionalidade:
- É SEMPRE o segundo campo do cenário (entre TABs)

4. resultado_esperado:
- SEMPRE: 'Direcionamento correto'

5. cenario:
- Deve começar com o entrypoint
- Concatenar com o restante do fluxo usando " > "
- REMOVER apenas o texto "Validar direcionamento"

6. nome_exibicao:
- DEVE SER IDÊNTICO ao campo cenario

7. Campos fixos:
- status_automacao = 'Operacional'
- plataforma = 'IOS'
- tipo_massa = 'Pós'

FORMATO DA RESPOSTA:
- Apenas SQL
- Um único INSERT com múltiplos VALUES
- Sem explicações
- Sem markdown

O número inicial DEVE ser exatamente: B{inicio}

O primeiro registro DEVE começar com B{inicio}
O segundo com B{inicio + 1}
O terceiro com B{inicio + 2}

CENÁRIOS:
{input_text}
"""

            with st.spinner("Gerando SQL..."):
                try:
                    resultado = gerar_com_retry(api_key, prompt)
                except Exception as exc:
                    st.error(f"Nao foi possivel gerar o SQL: {exc}")
                else:
                    resultado = resultado.replace("```sql", "").replace("```", "").strip()
                    st.session_state["resultado"] = resultado
                    st.session_state["cenarios_formatados"] = formatar_cenarios(input_text)
                    st.session_state["numero_inicial"] = inicio

if "resultado" in st.session_state:
    st.success("SQL gerado com sucesso.")

    tab_cenarios, tab_sql = st.tabs(["Cenarios formatados", "Insert SQL"])

    with tab_cenarios:
        cenarios_formatados = st.session_state.get("cenarios_formatados", [])
        numero_inicial = st.session_state.get("numero_inicial", inicio)

        if cenarios_formatados:
            for indice, cenario in enumerate(cenarios_formatados):
                st.code(f"B{numero_inicial + indice} | {cenario}", language="text")
        else:
            st.info("Nao foi possivel montar uma previa dos cenarios.")

    with tab_sql:
        botao_copiar_sql(st.session_state["resultado"])
        st.code(st.session_state["resultado"], language="sql")
