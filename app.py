import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Simulador de Fluxo de Pagamento",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
)

TEMAS = {
    "Claro (Windows)": {
        "app_bg": "#F3F3F3",
        "header_bg": "#F3F3F3",
        "sidebar_bg": "#FFFFFF",
        "sidebar_border": "#D4D4D4",
        "card_bg": "#FFFFFF",
        "card_border": "#CFCFCF",
        "card_shadow": "0 1px 2px rgba(0, 0, 0, 0.05)",
        "input_bg": "#FFFFFF",
        "input_text": "#111111",
        "input_border": "#B8B8B8",
        "placeholder_color": "#6E6E6E",
        "label_color": "#262626",
        "text_main": "#141414",
        "text_muted": "#3D3D3D",
        "th_bg": "#E4E4E4",
        "accent_primary": "#005A9E",
        "accent_construtora": "#0E6B0E",
        "accent_alerta": "#B83200",
        "badge_padrao_bg": "#005A9E",
        "badge_padrao_fg": "#FFFFFF",
        "badge_direta_bg": "#B83200",
        "badge_direta_fg": "#FFFFFF",
    },
    "Escuro": {
        "app_bg": "#0D0D0D",
        "header_bg": "#0D0D0D",
        "sidebar_bg": "#141414",
        "sidebar_border": "#2E2E2E",
        "card_bg": "#1A1A1A",
        "card_border": "#333333",
        "card_shadow": "none",
        "input_bg": "#262626",
        "input_text": "#FFFFFF",
        "input_border": "#3D3D3D",
        "placeholder_color": "#8E8E8E",
        "label_color": "#D4D4D4",
        "text_main": "#FFFFFF",
        "text_muted": "#B3B3B3",
        "th_bg": "#1F1F1F",
        "accent_primary": "#10B981",
        "accent_construtora": "#10B981",
        "accent_alerta": "#F97316",
        "badge_padrao_bg": "#10B981",
        "badge_padrao_fg": "#000000",
        "badge_direta_bg": "#F97316",
        "badge_direta_fg": "#000000",
    },
}


def aplicar_css(paleta: dict, is_light: bool):
    color_scheme = "light" if is_light else "dark"
    st.markdown(
        f"""
        <style>
            :root {{
                color-scheme: {color_scheme};
            }}
            .stApp,
            [data-testid="stAppViewContainer"],
            [data-testid="stMain"] {{
                background-color: {paleta["app_bg"]} !important;
                color: {paleta["text_main"]} !important;
            }}
            [data-testid="stHeader"] {{
                background-color: {paleta["header_bg"]} !important;
            }}
            [data-testid="stSidebar"] {{
                background-color: {paleta["sidebar_bg"]} !important;
                border-right: 1px solid {paleta["sidebar_border"]} !important;
            }}
            [data-testid="stSidebar"] label,
            [data-testid="stSidebar"] .stMarkdown p,
            [data-testid="stWidgetLabel"] label,
            [data-testid="stWidgetLabel"] p {{
                color: {paleta["label_color"]} !important;
                font-weight: 600 !important;
            }}
            .stTextInput input,
            .stNumberInput input,
            [data-baseweb="input"] input,
            [data-baseweb="select"] > div {{
                background-color: {paleta["input_bg"]} !important;
                color: {paleta["input_text"]} !important;
                border-color: {paleta["input_border"]} !important;
                -webkit-text-fill-color: {paleta["input_text"]} !important;
            }}
            .stTextInput input::placeholder,
            .stNumberInput input::placeholder {{
                color: {paleta["placeholder_color"]} !important;
                -webkit-text-fill-color: {paleta["placeholder_color"]} !important;
                opacity: 1 !important;
            }}
            .stNumberInput button {{
                background-color: {paleta["th_bg"]} !important;
                color: {paleta["input_text"]} !important;
                border-color: {paleta["input_border"]} !important;
            }}
            .stButton > button {{
                background-color: {paleta["input_bg"]} !important;
                color: {paleta["text_main"]} !important;
                border: 1px solid {paleta["input_border"]} !important;
                font-weight: 600 !important;
            }}
            .stButton > button:hover {{
                border-color: {paleta["accent_primary"]} !important;
                color: {paleta["accent_primary"]} !important;
            }}
            div[data-testid="stMetric"] {{
                background-color: {paleta["card_bg"]} !important;
                border: 1px solid {paleta["card_border"]} !important;
                border-radius: 6px;
                padding: 14px 16px;
                box-shadow: {paleta["card_shadow"]};
            }}
            div[data-testid="stMetric"] label,
            div[data-testid="stMetric"] [data-testid="stMetricLabel"] {{
                color: {paleta["text_muted"]} !important;
                font-size: 0.76rem !important;
                font-weight: 700 !important;
                letter-spacing: 0.03em;
            }}
            div[data-testid="stMetric"] div[data-testid="stMetricValue"] {{
                color: {paleta["text_main"]} !important;
                font-size: 1.45rem !important;
                font-weight: 700 !important;
            }}
            h1, h2, h3 {{
                color: {paleta["text_main"]} !important;
            }}
            .bloco-titulo {{
                font-size: 0.80rem;
                font-weight: 700;
                letter-spacing: 0.04em;
                margin-top: 10px;
                margin-bottom: 4px;
            }}
            .cor-primaria {{ color: {paleta["accent_primary"]} !important; }}
            .cor-construtora {{ color: {paleta["accent_construtora"]} !important; }}
            .cor-alerta {{ color: {paleta["accent_alerta"]} !important; }}
            .cor-texto {{ color: {paleta["text_main"]} !important; }}
            .subtexto-tema {{ color: {paleta["text_muted"]} !important; font-size: 0.84rem; }}
            .badge-padrao {{
                display: inline-block;
                background-color: {paleta["badge_padrao_bg"]};
                color: {paleta["badge_padrao_fg"]};
                font-weight: 700;
                font-size: 0.75rem;
                padding: 4px 10px;
                border-radius: 4px;
            }}
            .badge-direta {{
                display: inline-block;
                background-color: {paleta["badge_direta_bg"]};
                color: {paleta["badge_direta_fg"]};
                font-weight: 700;
                font-size: 0.75rem;
                padding: 4px 10px;
                border-radius: 4px;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def formatar_brl(valor: float) -> str:
    """Formata float para padrão brasileiro (R$ 1.234,56)."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def parse_brl(texto: str) -> float:
    """Converte string no formato brasileiro (1.234,56) ou simples para float."""
    if not texto or not str(texto).strip():
        return 0.0
    limpo = str(texto).replace("R$", "").replace(" ", "").replace("%", "").strip()
    if "," in limpo:
        limpo = limpo.replace(".", "").replace(",", ".")
    return float(limpo)


def formatar_pct(pct: float) -> str:
    """Formata percentual sem zeros desnecessários e com vírgula decimal."""
    texto = f"{pct:g}".replace(".", ",")
    return f"{texto}%"


def inicializar_estado():
    padroes = {
        "tema_escolhido": "Claro (Windows)",
        "vgv_str": "",
        "renda_str": "",
        "ato_str": "500,00",
        "qtd_mensais": 17,
        "pct_mensais": 35.0,
        "qtd_anuais": 2,
        "pct_anuais": 70.0,
        "tipologia": "2+ Dorms (10% VGV)",
        "modalidade": "Fluxo Padrão",
        "resultado_fluxo": None,
    }
    for chave, valor in padroes.items():
        if chave not in st.session_state:
            st.session_state[chave] = valor


def restaurar_padroes():
    st.session_state.vgv_str = ""
    st.session_state.renda_str = ""
    st.session_state.ato_str = "500,00"
    st.session_state.qtd_mensais = 17
    st.session_state.pct_mensais = 35.0
    st.session_state.qtd_anuais = 2
    st.session_state.pct_anuais = 70.0
    st.session_state.tipologia = "2+ Dorms (10% VGV)"
    st.session_state.modalidade = "Fluxo Padrão"
    st.session_state.resultado_fluxo = None


def gerar_fluxo():
    is_direta = "Direta" in st.session_state.modalidade

    try:
        vgv = parse_brl(st.session_state.vgv_str)
        renda = parse_brl(st.session_state.renda_str)
        ato_informado = parse_brl(st.session_state.ato_str)
    except ValueError:
        st.session_state.resultado_fluxo = {
            "erro": "Verifique os valores digitados em VGV, Renda ou Ato. Use números, pontos e vírgula."
        }
        return

    if vgv <= 0:
        st.session_state.resultado_fluxo = {
            "aviso": "Informe um Valor do Imóvel (VGV) válido e clique em Gerar Fluxo."
        }
        return

    if not is_direta and renda <= 0:
        st.session_state.resultado_fluxo = {
            "aviso": "Para o Fluxo Padrão, informe a Renda Bruta Familiar e clique em Gerar Fluxo."
        }
        return

    ato_ajus = ato_informado < 500.0
    ato = max(500.0, ato_informado)
    qtd_mensais = int(st.session_state.qtd_mensais)
    pct_mensais = float(st.session_state.pct_mensais)
    qtd_anuais = int(st.session_state.qtd_anuais)
    pct_anuais = float(st.session_state.pct_anuais)

    if not is_direta:
        parc_obra = renda * (pct_mensais / 100.0)
        total_obra = parc_obra * qtd_mensais

        parc_anual = renda * (pct_anuais / 100.0)
        total_anuais = parc_anual * qtd_anuais

        parc_chave = renda * 0.70
        total_chave = parc_chave

        is_1_dorm = "1 Dorm" in st.session_state.tipologia
        perc_vgv_pos = 0.15 if is_1_dorm else 0.10

        teto_pos_renda = (renda * 0.10) * 60
        teto_pos_vgv = vgv * perc_vgv_pos

        total_pos = min(teto_pos_renda, teto_pos_vgv)
        parc_pos = total_pos / 60
        criterio_limitante = (
            "trava de 10% da renda"
            if teto_pos_renda < teto_pos_vgv
            else f"trava de {int(perc_vgv_pos * 100)}% do VGV"
        )

        total_construtora = ato + total_obra + total_anuais + total_chave + total_pos
        saldo_financiar = max(0.0, vgv - total_construtora)

        linhas = [
            {"SÉRIE / ETAPA": "Ato (Sinal)", "QTD": "1x", "VALOR UNITÁRIO": formatar_brl(ato), "TOTAL DA SÉRIE": formatar_brl(ato)},
            {
                "SÉRIE / ETAPA": f"Mensais Obra ({formatar_pct(pct_mensais)} Renda)",
                "QTD": f"{qtd_mensais}x",
                "VALOR UNITÁRIO": formatar_brl(parc_obra),
                "TOTAL DA SÉRIE": formatar_brl(total_obra),
            },
            {
                "SÉRIE / ETAPA": f"Anuais ({formatar_pct(pct_anuais)} Renda)",
                "QTD": f"{qtd_anuais}x",
                "VALOR UNITÁRIO": formatar_brl(parc_anual),
                "TOTAL DA SÉRIE": formatar_brl(total_anuais),
            },
            {
                "SÉRIE / ETAPA": "Parcela Única Chaves (70% Renda)",
                "QTD": "1x",
                "VALOR UNITÁRIO": formatar_brl(parc_chave),
                "TOTAL DA SÉRIE": formatar_brl(total_chave),
            },
            {
                "SÉRIE / ETAPA": f"Pós-Chaves ({int(perc_vgv_pos * 100)}% VGV / 10% Renda)",
                "QTD": "60x",
                "VALOR UNITÁRIO": formatar_brl(parc_pos),
                "TOTAL DA SÉRIE": formatar_brl(total_pos),
            },
            {
                "SÉRIE / ETAPA": "Saldo Financiamento / FGTS",
                "QTD": "1x",
                "VALOR UNITÁRIO": formatar_brl(saldo_financiar),
                "TOTAL DA SÉRIE": formatar_brl(saldo_financiar),
            },
        ]

        perc_construtora = (total_construtora / vgv) * 100
        ato_nota = " (ajustado ao mínimo de R$ 500,00)" if ato_ajus else ""
        obs = (
            f"Ato: {formatar_brl(ato)}{ato_nota} | Mensais: {qtd_mensais}x de {formatar_brl(parc_obra)} ({formatar_pct(pct_mensais)} renda) | "
            f"Anuais: {qtd_anuais}x de {formatar_brl(parc_anual)} ({formatar_pct(pct_anuais)} renda). "
            f"Pós-Chaves definido pela {criterio_limitante} ({formatar_brl(parc_pos)}/mês) | "
            f"Série construtora: {perc_construtora:.1f}% do VGV."
        )

        st.session_state.resultado_fluxo = {
            "is_direta": False,
            "m1": formatar_brl(total_construtora),
            "m2": formatar_brl(saldo_financiar),
            "m3": formatar_brl(parc_obra),
            "linhas": linhas,
            "obs": obs,
            "alerta": None,
        }

    else:
        total_pre = vgv * 0.35
        total_pos = vgv * 0.65

        if ato >= total_pre:
            ato_efetivo = total_pre
            parc_obra = 0.0
            total_obra = 0.0
        else:
            ato_efetivo = ato
            total_obra = total_pre - ato_efetivo
            parc_obra = total_obra / 17

        parc_pos_48 = total_pos / 48

        linhas = [
            {
                "SÉRIE / ETAPA": "Ato (Composição 35% Pré)",
                "QTD": "1x",
                "VALOR UNITÁRIO": formatar_brl(ato_efetivo),
                "TOTAL DA SÉRIE": formatar_brl(ato_efetivo),
            },
            {
                "SÉRIE / ETAPA": "Mensais Obra (Saldo 35% Pré)",
                "QTD": "17x",
                "VALOR UNITÁRIO": formatar_brl(parc_obra),
                "TOTAL DA SÉRIE": formatar_brl(total_obra),
            },
            {
                "SÉRIE / ETAPA": "Pós-Chaves Tabela Direta (65% VGV)",
                "QTD": "48x",
                "VALOR UNITÁRIO": formatar_brl(parc_pos_48),
                "TOTAL DA SÉRIE": formatar_brl(total_pos),
            },
        ]

        alerta = None
        if renda > 0 and parc_obra > (renda * 0.35):
            alerta = f"Atenção: parcela mensal da obra excede 35% da renda informada ({formatar_brl(renda * 0.35)})."

        obs = (
            f"Tabela Direta: 35% Pré-Chaves ({formatar_brl(total_pre)}) + "
            f"65% Pós-Chaves em 48x ({formatar_brl(total_pos)})."
        )

        st.session_state.resultado_fluxo = {
            "is_direta": True,
            "m1": formatar_brl(vgv),
            "m2": "R$ 0,00 (Direto)",
            "m3": formatar_brl(parc_obra),
            "linhas": linhas,
            "obs": obs,
            "alerta": alerta,
        }


def main():
    inicializar_estado()

    with st.sidebar:
        st.radio(
            "Tema Visual",
            options=["Claro (Windows)", "Escuro"],
            horizontal=True,
            key="tema_escolhido",
        )
        tema_atual = st.session_state.tema_escolhido
        paleta = TEMAS[tema_atual]
        aplicar_css(paleta, is_light=(tema_atual == "Claro (Windows)"))

        st.markdown("<div class='bloco-titulo cor-primaria'>PARÂMETROS DA PROPOSTA</div>", unsafe_allow_html=True)
        st.markdown("<div class='subtexto-tema'>Use vírgula para centavos (ex.: 260.000,00).</div>", unsafe_allow_html=True)
        st.markdown("---")

        st.text_input("Valor do Imóvel (VGV)", key="vgv_str", placeholder="Ex: 260.000,00")
        st.text_input("Renda Bruta Familiar", key="renda_str", placeholder="Ex: 4.500,00")
        st.text_input("Valor do Ato (Mínimo R$ 500,00)", key="ato_str", placeholder="500,00")

        is_direta = "Direta" in st.session_state.modalidade

        st.markdown("<div class='bloco-titulo cor-construtora'>MENSAIS OBRA (MANUAL)</div>", unsafe_allow_html=True)
        c_m1, c_m2 = st.columns(2)
        with c_m1:
            st.number_input("Qtd Parcelas", min_value=0, step=1, key="qtd_mensais", disabled=is_direta)
        with c_m2:
            st.number_input("% da Renda", min_value=0.0, step=1.0, format="%.1f", key="pct_mensais", disabled=is_direta)

        st.markdown("<div class='bloco-titulo cor-alerta'>ANUAIS (MANUAL)</div>", unsafe_allow_html=True)
        c_a1, c_a2 = st.columns(2)
        with c_a1:
            st.number_input("Qtd Anuais", min_value=0, step=1, key="qtd_anuais", disabled=is_direta)
        with c_a2:
            st.number_input("% da Renda", min_value=0.0, step=1.0, format="%.1f", key="pct_anuais", disabled=is_direta)

        st.markdown("<div class='bloco-titulo cor-texto'>REGRAS E MODALIDADE</div>", unsafe_allow_html=True)
        st.selectbox(
            "Tipologia da Unidade (Pós-Chaves)",
            ["2+ Dorms (10% VGV)", "1 Dorm (15% VGV)"],
            key="tipologia",
            disabled=is_direta,
        )
        st.radio(
            "Modalidade de Pagamento",
            ["Fluxo Padrão", "Tabela Direta (35/65)"],
            key="modalidade",
        )

        st.markdown("---")
        st.button("Gerar Fluxo", on_click=gerar_fluxo, type="primary", use_container_width=True)
        st.button("Limpar / Restaurar Padrões", on_click=restaurar_padroes, use_container_width=True)

    tema_atual = st.session_state.get("tema_escolhido", "Claro (Windows)")
    paleta = TEMAS[tema_atual]
    aplicar_css(paleta, is_light=(tema_atual == "Claro (Windows)"))
    is_direta = "Direta" in st.session_state.modalidade

    col_tit, col_badge = st.columns([4, 1])
    with col_tit:
        st.markdown("## Simulador de Fluxo de Pagamento")
    with col_badge:
        st.markdown("<br>", unsafe_allow_html=True)
        if is_direta:
            st.markdown("<div style='text-align:right;'><span class='badge-direta'>TABELA DIRETA 35/65</span></div>", unsafe_allow_html=True)
        else:
            st.markdown("<div style='text-align:right;'><span class='badge-padrao'>FLUXO PADRÃO</span></div>", unsafe_allow_html=True)

    res = st.session_state.resultado_fluxo

    if not res:
        m1, m2, m3 = st.columns(3)
        m1.metric("TOTAL CONSTRUTORA", "R$ 0,00")
        m2.metric("SALDO A FINANCIAR / FGTS", "R$ 0,00")
        m3.metric("PARCELA MENSAL OBRA", "R$ 0,00")
        st.info("Preencha os dados na barra lateral e clique em **Gerar Fluxo**.")
        return

    if "erro" in res:
        st.error(res["erro"])
        return

    if "aviso" in res:
        st.warning(res["aviso"])
        return

    m1, m2, m3 = st.columns(3)
    m1.metric("TOTAL CONSTRUTORA", res["m1"])
    m2.metric("SALDO A FINANCIAR / FGTS", res["m2"])
    m3.metric("PARCELA MENSAL OBRA", res["m3"])

    df_fluxo = pd.DataFrame(res["linhas"])
    st.dataframe(
        df_fluxo,
        use_container_width=True,
        hide_index=True,
        column_config={
            "SÉRIE / ETAPA": st.column_config.TextColumn("SÉRIE / ETAPA", width="large"),
            "QTD": st.column_config.TextColumn("QTD", width="small"),
            "VALOR UNITÁRIO": st.column_config.TextColumn("VALOR UNITÁRIO", width="medium"),
            "TOTAL DA SÉRIE": st.column_config.TextColumn("TOTAL DA SÉRIE", width="medium"),
        },
    )

    st.caption(res["obs"])
    if res.get("alerta"):
        st.warning(res["alerta"])


if __name__ == "__main__":
    main()