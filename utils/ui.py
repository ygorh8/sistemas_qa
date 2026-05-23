import streamlit as st


def aplicar_tema():
    st.markdown("""
    <style>
        :root {
            --qa-bg: #0b1117;
            --qa-bg-soft: #101922;
            --qa-ink: #ecf4f3;
            --qa-muted: #9fb0b7;
            --qa-surface: rgba(16, 25, 34, 0.94);
            --qa-surface-2: rgba(20, 31, 42, 0.92);
            --qa-line: rgba(148, 163, 184, 0.22);
            --qa-green: #2dd4bf;
            --qa-coral: #fb7185;
            --qa-gold: #facc15;
        }

        .stApp {
            background:
                radial-gradient(circle at 18% 12%, rgba(45, 212, 191, 0.13), transparent 32%),
                radial-gradient(circle at 78% 0%, rgba(251, 113, 133, 0.10), transparent 29%),
                linear-gradient(180deg, #0b1117 0%, #0d141c 48%, #090e14 100%);
            color: var(--qa-ink);
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2.5rem;
            max-width: 1280px;
        }

        [data-testid="stSidebar"] {
            border-right: 1px solid var(--qa-line);
            background: rgba(9, 14, 20, 0.96);
        }

        h1, h2, h3 {
            color: var(--qa-ink);
            letter-spacing: 0;
        }

        p, label, [data-testid="stMarkdownContainer"] {
            color: var(--qa-ink);
        }

        .qa-hero {
            padding: 1.5rem 1.6rem;
            border: 1px solid var(--qa-line);
            border-left: 6px solid var(--qa-green);
            border-radius: 8px;
            background: var(--qa-surface);
            box-shadow: 0 18px 42px rgba(0, 0, 0, 0.22);
            margin-bottom: 1.1rem;
        }

        .qa-eyebrow {
            color: var(--qa-green);
            font-size: 0.84rem;
            font-weight: 700;
            margin-bottom: 0.35rem;
            text-transform: uppercase;
        }

        .qa-hero h1 {
            font-size: clamp(1.85rem, 2rem, 2.35rem);
            margin: 0 0 0.45rem;
        }

        .qa-hero p {
            color: var(--qa-muted);
            font-size: 1.02rem;
            margin: 0;
        }

        .qa-step {
            min-height: 94px;
            padding: 0.95rem 1rem;
            border: 1px solid var(--qa-line);
            border-radius: 8px;
            background: var(--qa-surface-2);
        }

        .qa-step strong {
            color: var(--qa-green);
            display: block;
            font-size: 0.82rem;
            margin-bottom: 0.28rem;
            text-transform: uppercase;
        }

        .qa-step span {
            color: var(--qa-ink);
            display: block;
            font-weight: 600;
        }

        .qa-device-state {
            border: 1px solid var(--qa-line);
            border-radius: 6px;
            color: var(--qa-muted);
            display: inline-block;
            font-size: 0.82rem;
            margin-bottom: 0.6rem;
            padding: 0.18rem 0.5rem;
        }

        .qa-device-state.busy {
            background: rgba(251, 113, 133, 0.14);
            border-color: rgba(251, 113, 133, 0.38);
            color: #fda4af;
        }

        .qa-device-state.ready {
            background: rgba(45, 212, 191, 0.12);
            border-color: rgba(45, 212, 191, 0.34);
            color: var(--qa-green);
        }

        [data-testid="stMetric"] {
            background: var(--qa-surface-2);
            border: 1px solid var(--qa-line);
            border-radius: 8px;
            padding: 0.8rem 0.95rem;
        }

        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: var(--qa-surface);
            border-color: var(--qa-line);
            border-radius: 8px;
            box-shadow: 0 16px 34px rgba(0, 0, 0, 0.18);
        }

        .stButton > button,
        .stDownloadButton > button {
            border-radius: 6px;
            border: 1px solid rgba(45, 212, 191, 0.28);
            background: rgba(17, 24, 39, 0.98);
            color: var(--qa-ink);
            min-height: 2.45rem;
            font-weight: 600;
        }

        .stButton > button[kind="primary"] {
            background: #0f766e;
            color: #ffffff;
        }

        [data-testid="stTextArea"] textarea,
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input {
            background: #0f1720;
            border-color: var(--qa-line);
            color: var(--qa-ink);
            border-radius: 6px;
        }

        [data-testid="stCodeBlock"],
        pre {
            background: #071018 !important;
            border-color: var(--qa-line) !important;
        }
    </style>
    """, unsafe_allow_html=True)


def cabecalho_pagina(titulo, descricao, etiqueta="Sistema QA"):
    st.markdown(
        f"""
        <section class="qa-hero">
            <div class="qa-eyebrow">{etiqueta}</div>
            <h1>{titulo}</h1>
            <p>{descricao}</p>
        </section>
        """,
        unsafe_allow_html=True,
    )


def esconder_menu_padrao():
    st.markdown("""
    <style>

    /* Remove menu de páginas */
    [data-testid="stSidebarNav"] {
        display: none;
    }

    ul[data-testid="stSidebarNavItems"] {
        display: none;
    }

    nav[data-testid="stSidebarNav"] {
        display: none;
    }

    </style>
    """, unsafe_allow_html=True)
