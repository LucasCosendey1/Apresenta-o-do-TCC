# -*- coding: utf-8 -*-
"""
Apresentação TCC — Modernização do Portal da Transparência de Itabaiana-PB
Autor: Lucas S. Cosendey | Orientadora: Else Caroline
Executar: streamlit run app.py
"""
import streamlit as st
import pandas as pd
import base64
import streamlit.components.v1 as components
from pathlib import Path

BASE_DIR = Path(__file__).parent
IMG_UEPB = BASE_DIR / "UEPB.png"
IMG_ITABAIANA = BASE_DIR / "Itabaiana.png"
IMG_SISTEMA_ANTIGO = BASE_DIR / "Sistema antigo.png"
IMG_SISTEMA_NOVO = BASE_DIR / "Sistema novo.png"
IMG_INICIO_ANTIGO = BASE_DIR / "inicio do sistema anterior.png"
IMG_INICIO_NOVO = BASE_DIR / "inicio do sistema novo.png"

st.set_page_config(
    page_title="TCC — Portal da Transparência de Itabaiana-PB",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------- CSS (tema branco e marrom)
MARROM = "#6F4E37"
MARROM_ESCURO = "#4B3423"
BEGE = "#F5EFE6"

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Source+Sans+3:wght@300;400;600&display=swap');

    .stApp {{ background: #FFFFFF; }}
    #MainMenu, footer, header {{ visibility: hidden; }}

    h1, h2, h3 {{ font-family: 'Playfair Display', serif !important; color: {MARROM_ESCURO} !important; }}
    p, li, div {{ font-family: 'Source Sans 3', sans-serif; }}

    .slide-title {{
        font-family: 'Playfair Display', serif;
        font-size: 2.6rem; font-weight: 700; color: {MARROM_ESCURO};
        border-bottom: 4px solid {MARROM}; display: inline-block;
        padding-bottom: .3rem; margin-bottom: 1.5rem;
    }}
    .slide-text {{
        font-size: 1.25rem; line-height: 1.8; color: #333;
        text-align: justify; max-width: 1000px;
    }}
    .capa-uni {{ letter-spacing: .35em; font-size: .95rem; color: {MARROM}; text-transform: uppercase; }}
    .capa-titulo {{
        font-family: 'Playfair Display', serif; font-size: 3.4rem;
        font-weight: 700; color: {MARROM_ESCURO}; line-height: 1.15; margin: 1rem 0;
    }}
    .capa-sub {{ font-size: 1.4rem; color: {MARROM}; margin-bottom: 2.5rem; }}
    .capa-autor {{ font-size: 1.1rem; color: #555; }}

    .card {{
        background: {BEGE}; border-left: 6px solid {MARROM};
        border-radius: 8px; padding: 1.4rem 1.6rem; margin-bottom: 1rem;
        font-size: 1.1rem; line-height: 1.7; color: #333;
    }}
    .card h4 {{
        font-family: 'Playfair Display', serif; color: {MARROM_ESCURO};
        margin: 0 0 .6rem 0; font-size: 1.25rem;
    }}
    .metric-big {{
        font-family: 'Playfair Display', serif; font-size: 3rem;
        font-weight: 700; color: {MARROM}; text-align: center;
    }}
    .metric-label {{ text-align: center; color: #666; font-size: 1rem; }}

    div.stButton > button {{
        background: {MARROM}; color: #fff; border: none; border-radius: 6px;
        padding: .5rem 1.4rem; font-weight: 600;
    }}
    div.stButton > button:hover {{ background: {MARROM_ESCURO}; color: #fff; }}
    .progresso {{ text-align: center; color: {MARROM}; font-size: .95rem; letter-spacing: .2em; }}

    /* ---------- Capa ---------- */
    .capa-frame {{
        position: relative; overflow: hidden; border-radius: 4px;
        background:
            repeating-linear-gradient(135deg, rgba(111,78,55,.07) 0 2px, transparent 2px 42px),
            repeating-linear-gradient(45deg, rgba(111,78,55,.07) 0 2px, transparent 2px 42px),
            #FFFFFF;
        min-height: 640px; padding: 3rem 6rem 3rem 4rem;
    }}
    .capa-frame::before {{
        content: ""; position: absolute; top: 0; right: 0; bottom: 0; width: 90px;
        background:
            repeating-linear-gradient(45deg, {MARROM} 0 3px, transparent 3px 22px),
            repeating-linear-gradient(-45deg, {MARROM} 0 3px, transparent 3px 22px);
        opacity: .55; z-index: 1;
    }}
    .capa-grid-left {{
        content: ""; position: absolute; top: 0; left: 0; bottom: 0; width: 90px;
        background:
            repeating-linear-gradient(45deg, {MARROM} 0 3px, transparent 3px 22px),
            repeating-linear-gradient(-45deg, {MARROM} 0 3px, transparent 3px 22px);
        opacity: .55; z-index: 1;
    }}
    .capa-content {{ position: relative; z-index: 2; text-align: center; }}
    .capa-uepb-label {{
        font-size: .8rem; letter-spacing: .18em; color: #555; margin-top: .3rem;
    }}
    .capa-titulo2 {{
        font-family: 'Source Sans 3', sans-serif; font-weight: 700;
        font-size: 2.4rem; color: #4A4A4A; line-height: 1.25; margin: 1.4rem 0 1.6rem;
    }}
    .capa-sub2 {{
        font-weight: 700; font-size: 1.15rem; color: #1E3A8A; margin: 1.4rem 0 2.5rem;
    }}
    .capa-autor2 {{
        text-align: center; font-size: 1.05rem; color: #333; line-height: 2;
        margin-top: 3rem;
    }}

    /* ---------- Transições ---------- */
    @keyframes fadeSlideIn {{
        from {{ opacity: 0; transform: translateY(18px); }}
        to   {{ opacity: 1; transform: translateY(0); }}
    }}
    .fade-item {{ animation: fadeSlideIn .6s ease both; }}

    /* ---------- Sumário clicável ---------- */
    .sumario-btn button {{
        background: {BEGE} !important; color: {MARROM_ESCURO} !important;
        border: none !important; border-left: 6px solid {MARROM} !important;
        border-radius: 8px !important; padding: .8rem 1.2rem !important;
        text-align: left !important; font-weight: 600 !important;
        width: 100% !important; margin-bottom: .6rem !important;
        box-shadow: none !important; transition: background .2s ease;
    }}
    .sumario-btn button:hover {{ background: #EADFC8 !important; color: {MARROM_ESCURO} !important; }}
    .sumario-btn button p {{ font-family: 'Source Sans 3', sans-serif !important; font-size: 1.05rem !important; }}

    /* ---------- Pilastras (Referencial Teórico) ---------- */
    .pillars-row {{ display: flex; gap: 1.6rem; align-items: flex-end; margin-top: .5rem; }}
    .pillar-col {{ flex: 1; text-align: left; }}
    .pillar-col ul {{ padding-left: 1.1rem; margin: 0 0 1.2rem 0; color: #333; font-size: 1rem; line-height: 1.65; }}
    .pillar-graphic {{ width: 64px; margin: 0 auto; }}
    .pillar-capital {{
        width: 64px; height: 12px; background: linear-gradient(180deg, #EDE0C8, #C9AF83);
        border-radius: 2px; box-shadow: 0 2px 0 {MARROM};
    }}
    .pillar-shaft {{
        width: 30px; height: 110px; margin: 0 auto;
        background: repeating-linear-gradient(100deg, #EDE0C8 0 5px, #D8C4A0 5px 10px);
        border-left: 1px solid #C9AF83; border-right: 1px solid #C9AF83;
    }}
    .pillar-base {{
        width: 64px; height: 14px; margin-top: -2px; background: linear-gradient(0deg, #EDE0C8, #C9AF83);
        border-radius: 2px; box-shadow: 0 -2px 0 {MARROM};
    }}
    .pillar-label {{
        text-align: center; font-weight: 700; color: {MARROM_ESCURO}; margin-bottom: .6rem;
        font-family: 'Playfair Display', serif; font-size: 1.05rem;
    }}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------- helpers
# token que muda a cada navegação, forçando o HTML a ser reconstruído no
# navegador (o que reinicia as animações CSS de entrada)
NAV_TOKEN = st.session_state.get("nav_count", 0)
# delay usado pelas seções dentro da página "Conteúdo" para criar um efeito
# de entrada escalonado entre os tópicos
CURRENT_DELAY = 0.0

def _fade(html, delay=None, anchor=None):
    d = CURRENT_DELAY if delay is None else delay
    anchor_attr = f' id="{anchor}"' if anchor else ""
    return (f'<div class="fade-item" data-nav="{NAV_TOKEN}"{anchor_attr} '
            f'style="animation-delay:{d}s;">{html}</div>')

def titulo(t, anchor=None):
    st.markdown(_fade(f'<div class="slide-title">{t}</div>', anchor=anchor), unsafe_allow_html=True)

def texto(t):
    st.markdown(_fade(f'<div class="slide-text">{t}</div>'), unsafe_allow_html=True)

def card(titulo_c, corpo):
    st.markdown(_fade(f'<div class="card"><h4>{titulo_c}</h4>{corpo}</div>'), unsafe_allow_html=True)

# ---------------------------------------------------------------- slides
def _img_b64(path):
    if not path.exists():
        return ""
    return base64.b64encode(path.read_bytes()).decode()

def slide_capa():
    uepb_b64 = _img_b64(IMG_UEPB)
    itabaiana_b64 = _img_b64(IMG_ITABAIANA)
    uepb_tag = f'<img src="data:image/png;base64,{uepb_b64}" style="height:70px;">' if uepb_b64 else ""
    itabaiana_tag = f'<img src="data:image/png;base64,{itabaiana_b64}" style="height:80px;">' if itabaiana_b64 else ""

    st.markdown(f"""
    <div class="capa-frame">
        <div class="capa-grid-left"></div>
        <div class="capa-content">
            {uepb_tag}
            <div class="capa-uepb-label">UNIVERSIDADE ESTADUAL DA<br>PARAÍBA</div>
            <div class="capa-titulo2">Modernização do portal<br>de transparência da:</div>
            {itabaiana_tag}
            <div class="capa-sub2">Dados Abertos e Acesso à Informação</div>
            <div class="capa-autor2">
                <b>Autor:</b> Lucas S. Cosendey<br>
                <b>Orientador:</b> Else Caroline
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

SUMARIO_ITENS = [
    ("Introdução", 2, "sec-introducao"),
    ("Contextualização", 2, "sec-contextualizacao"),
    ("Justificativa", 2, "sec-justificativa"),
    ("Objetivos", 2, "sec-objetivos"),
    ("Referencial Teórico", 2, "sec-referencial"),
    ("Metodologia", 2, "sec-metodologia"),
    ("Levantamento de Requisitos", 2, "sec-requisitos"),
    ("Arquitetura da Solução", 2, "sec-arquitetura"),
    ("Desenvolvimento", 2, "sec-desenvolvimento"),
    ("Comparação entre Sistemas", 2, "sec-comparacao"),
    ("Conclusão", 2, "sec-conclusao"),
    ("Referências", 3, None),
]

def _ir_para(destino_slide, anchor):
    st.session_state.slide = destino_slide
    st.session_state.nav_count = st.session_state.get("nav_count", 0) + 1
    st.session_state.scroll_to = anchor
    st.rerun()

def slide_sumario():
    titulo("Sumário")
    c1, c2 = st.columns(2)
    metade = (len(SUMARIO_ITENS) + 1) // 2
    for i, (item, destino, anchor) in enumerate(SUMARIO_ITENS, 3):
        col = c1 if i - 3 < metade else c2
        with col:
            st.markdown('<div class="sumario-btn">', unsafe_allow_html=True)
            if st.button(f"{i:02d}   {item}", key=f"sumario-{i}", use_container_width=True):
                _ir_para(destino, anchor)
            st.markdown('</div>', unsafe_allow_html=True)

def slide_introducao(anchor=None):
    titulo("Introdução", anchor=anchor)
    texto("A Lei nº 12.527/2011, conhecida como LAI (Lei de Acesso à Informação), regulamenta o direito "
          "de qualquer cidadão acessar informações públicas e estabelece que os órgãos e entidades da "
          "administração pública devem divulgar essas informações de forma transparente, "
          "independentemente de solicitação.")
    st.markdown("<br>", unsafe_allow_html=True)
    texto("A Lei Complementar nº 131/2009, conhecida como Lei da Transparência, alterou a Lei de "
          "Responsabilidade Fiscal para ampliar a transparência na gestão dos recursos públicos. Ela "
          "determina que a União, os Estados, o Distrito Federal e os Municípios disponibilizem, em "
          "tempo real e por meio da internet, informações detalhadas sobre a execução orçamentária e "
          "financeira, incluindo receitas, despesas, pagamentos, licitações e contratos.")

def slide_contextualizacao(anchor=None):
    titulo("Contextualização", anchor=anchor)
    texto("O município de Itabaiana, localizado no estado da Paraíba, utilizava um Portal da "
          "Transparência desenvolvido em WordPress, PHP e MySQL.")
    st.markdown("<br>", unsafe_allow_html=True)
    texto("O antigo Portal da Transparência de Itabaiana apresentava limitações tecnológicas, problemas "
          "de desempenho, inconsistências funcionais e uma interface pouco intuitiva. Como consequência, "
          "o acesso às informações era comprometido e a fiscalização pela sociedade tornava-se mais "
          "difícil.")

def slide_justificativa(anchor=None):
    titulo("Justificativa", anchor=anchor)
    texto("A realização deste trabalho justifica-se, em primeiro lugar, pela obrigação legal imposta aos "
          "municípios brasileiros. A Lei Complementar nº 131/2009 e o art. 8º da LAI estabelecem a "
          "obrigatoriedade da divulgação de informações públicas na internet, bem como requisitos "
          "técnicos para os sítios eletrônicos oficiais, como ferramentas de pesquisa, disponibilização "
          "de dados em formatos abertos e acessibilidade. O Portal da Transparência anteriormente "
          "mantido pelo município de Itabaiana-PB não atendia integralmente a essas exigências, tornando "
          "sua modernização uma necessidade administrativa e jurídica, e não apenas uma decisão de "
          "gestão.")

def slide_objetivos(anchor=None):
    titulo("Objetivos", anchor=anchor)
    c1, c2 = st.columns(2)
    with c1:
        card("🎯 Geral",
             "Analisar o processo de modernização tecnológica do Portal da Transparência de Itabaiana-PB, "
             "avaliando os impactos da migração de WordPress/PHP para Next.js quanto ao desempenho, à "
             "consistência das funcionalidades e ao atendimento dos requisitos de transparência pública.")
    with c2:
        card("📌 Específicos",
             "Descrever a arquitetura da solução anterior, Apresentar o novo conjunto de tecnologias, "
             "Analisar os recursos implementados para melhoria da experiência do "
             "usuário, Avaliar as funcionalidades de visualização e exportação de dados e por fim "
             "Comparar as duas versões de forma técnica.")

def _pillar_svg():
    return ('<div class="pillar-graphic">'
            '<div class="pillar-capital"></div>'
            '<div class="pillar-shaft"></div>'
            '<div class="pillar-base"></div>'
            '</div>')

def slide_referencial(anchor=None):
    titulo("Referencial Teórico", anchor=anchor)
    pilares = [
        ("Fundamentos", ["Transparência ativa", "Controle social", "Acesso à informação"]),
        ("Transparência Ativa", ["Divulgação de receitas, despesas, contratos e licitações",
                                  "Necessidade de atualização contínua",
                                  "Dificuldades encontradas em portais municipais"]),
        ("Controle Social", ["Transparência ativa", "Visualização de informações",
                              "Gráficos interativos", "Exportação de dados",
                              "Apoio ao controle social", "Acesso à informação"]),
        ("Tecnologias Adotadas", ["Next.js e React", "TypeScript", "APIs integradas",
                                   "Melhor desempenho e escalabilidade"]),
    ]
    itens_html = ""
    for nome, itens in pilares:
        lis = "".join(f"<li>{it}</li>" for it in itens)
        itens_html += (f'<div class="pillar-col"><div class="pillar-label">{nome}</div>'
                        f'<ul>{lis}</ul>{_pillar_svg()}</div>')
    st.markdown(_fade(f'<div class="pillars-row">{itens_html}</div>'), unsafe_allow_html=True)

def slide_metodologia(anchor=None):
    titulo("Metodologia", anchor=anchor)
    card("Classificação da pesquisa",
         "Pesquisa aplicada, de caráter descritivo e conduzida como estudo de caso. A abordagem foi "
         "predominantemente qualitativa, complementada por medições de desempenho e testes de "
         "usabilidade para avaliar a modernização do Portal da Transparência de Itabaiana-PB.")
    card("Local e período",
         "A pesquisa foi realizada no município de Itabaiana-PB, durante o desenvolvimento do novo Portal "
         "da Transparência, conduzido entre <b>fevereiro e abril de 2026</b> pela <b>Honey Labs</b> para a "
         "Prefeitura Municipal.")

def slide_requisitos(anchor=None):
    titulo("Levantamento de Requisitos", anchor=anchor)
    texto("O levantamento de requisitos foi realizado a partir da análise técnica e funcional do portal "
          "anteriormente utilizado pelo município, de reuniões com a gestão municipal para identificação "
          "das necessidades do sistema e da análise da legislação aplicável, especialmente o art. 8º, "
          "§ 3º, da Lei de Acesso à Informação (LAI).")
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        card("❌ Portal Anterior",
             "• Interface pouco organizada<br>• Filtros inconsistentes<br>• Ausência de gráficos<br>"
             "• Exportação limitada<br>• Navegação pouco intuitiva")
    with c2:
        card("✅ Portal Novo",
             "• Interface reorganizada e padronizada<br>• Filtros avançados<br>• Visualizações gráficas<br>"
             "• Exportação em múltiplos formatos<br>• Melhor experiência do usuário")

    if IMG_INICIO_ANTIGO.exists() or IMG_INICIO_NOVO.exists():
        st.markdown("<br>", unsafe_allow_html=True)
        c3, c4 = st.columns(2)
        with c3:
            if IMG_INICIO_ANTIGO.exists():
                st.image(str(IMG_INICIO_ANTIGO), use_container_width=True)
            st.markdown('<p style="text-align:center;font-size:.9rem;color:#666;">'
                        'Tela inicial do portal antigo</p>', unsafe_allow_html=True)
        with c4:
            if IMG_INICIO_NOVO.exists():
                st.image(str(IMG_INICIO_NOVO), use_container_width=True)
            st.markdown('<p style="text-align:center;font-size:.9rem;color:#666;">'
                        'Tela inicial do portal novo</p>', unsafe_allow_html=True)

def slide_arquitetura(anchor=None):
    titulo("Arquitetura da Solução", anchor=anchor)
    texto("A solução foi desenvolvida com Next.js e React, integrando front-end e back-end em uma única "
          "aplicação. A arquitetura é composta por páginas públicas, componentes reutilizáveis, "
          "gerenciamento de estado e APIs responsáveis pelo acesso aos dados e à comunicação com os "
          "sistemas da Prefeitura.")
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    componentes = [
        ("🌐", "Páginas públicas"),
        ("🧩", "Componentes reutilizáveis"),
        ("⚙️", "Gerenciamento de estado"),
        ("🔗", "APIs de acesso aos dados e comunicação com a Prefeitura"),
    ]
    for col, (icone, nome) in zip((c1, c2, c3, c4), componentes):
        with col:
            st.markdown(f'<div class="card" style="text-align:center;min-height:150px;">'
                        f'<div style="font-size:2rem;">{icone}</div>{nome}</div>', unsafe_allow_html=True)

def slide_desenvolvimento(anchor=None):
    titulo("Desenvolvimento", anchor=anchor)
    texto("O desenvolvimento ocorreu entre fevereiro e abril de 2026. A avaliação dos resultados "
          "apoiou-se em dois critérios. O primeiro foi a comparação funcional entre as duas versões do "
          "portal, verificando o atendimento aos requisitos técnicos da Lei de Acesso à Informação e à "
          "exigência de atualização em tempo real da Lei 131/2009. O segundo critério foi o desempenho,"
          "medido pelo tempo de carregamento dos dados das tabelas nas duas versões do sistema")

def slide_comparacao(anchor=None):
    titulo("Comparação entre os Sistemas", anchor=anchor)
    if IMG_SISTEMA_ANTIGO.exists() or IMG_SISTEMA_NOVO.exists():
        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<p style="text-align:center;font-weight:600;color:#4B3423;">Portal Antigo</p>', unsafe_allow_html=True)
            if IMG_SISTEMA_ANTIGO.exists():
                st.image(str(IMG_SISTEMA_ANTIGO), use_container_width=True)
        with c2:
            st.markdown('<p style="text-align:center;font-weight:600;color:#4B3423;">Portal Novo</p>', unsafe_allow_html=True)
            if IMG_SISTEMA_NOVO.exists():
                st.image(str(IMG_SISTEMA_NOVO), use_container_width=True)
        st.markdown("<br>", unsafe_allow_html=True)
    df = pd.DataFrame({
        "Critério": ["Plataforma", "Banco de dados", "Tempo médio de resposta", "Filtros",
                     "Visualização gráfica", "Escolha de campos dos gráficos", "Exportação"],
        "Portal Antigo": ["WordPress + PHP", "MySQL", "≈ 8 segundos",
                          "Parciais (inconsistentes em diversas páginas)", "Inexistente ou parcial",
                          "Não disponível", "Parcial (arquivos vazios em diversas páginas)"],
        "Portal Novo": ["Next.js + React + TypeScript", "MySQL", "≈ 95 ms",
                        "Funcionais em todas as páginas", "Disponível em todas as páginas",
                        "Disponível", "Funcional em CSV, XLSX, PDF e JSON"],
    })
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="metric-big">≈ 8 s</div><div class="metric-label">resposta — portal antigo</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-big">≈ 95 ms</div><div class="metric-label">resposta — portal novo</div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-big">~98%</div><div class="metric-label">redução no tempo de resposta</div>', unsafe_allow_html=True)
    st.caption("Tempo médio obtido a partir de 10 medições consecutivas no Google Chrome DevTools, com cache desabilitado.")

def slide_conclusao(anchor=None):
    titulo("Conclusão", anchor=anchor)
    texto("A modernização do Portal da Transparência de Itabaiana-PB <b>alcançou os objetivos "
          "propostos</b>, proporcionando melhorias significativas no desempenho, na organização das "
          "informações e nas funcionalidades disponíveis.")
    st.markdown("<br>", unsafe_allow_html=True)
    texto("A nova arquitetura reduziu o tempo médio de carregamento de aproximadamente <b>8 segundos para 95 "
          "milissegundo </b>, tornando o acesso às informações públicas mais eficiente e fortalecendo a "
          "<b>transparência ativa</b> do município.")

def slide_referencias():
    titulo("Referências")
    refs = [
        "BRASIL. Lei Complementar nº 101, de 4 de maio de 2000 (Lei de Responsabilidade Fiscal).",
        "BRASIL. Lei Complementar nº 131, de 27 de maio de 2009 (Lei da Transparência).",
        "BRASIL. Lei nº 12.527, de 18 de novembro de 2011 (Lei de Acesso à Informação).",
        "BRASIL. Lei nº 13.709, de 14 de agosto de 2018 (LGPD).",
        "BRASIL. Modelo de Acessibilidade em Governo Eletrônico (eMAG), 2014.",
        "CRUZ, C. F. et al. Transparência da gestão pública municipal, 2012.",
        "RAUPP, F. M.; PINHO, J. A. G. Transparência em câmaras municipais, 2011.",
    ]
    for r in refs:
        st.markdown(f'<div class="slide-text" style="margin-bottom:.6rem;">• {r}</div>', unsafe_allow_html=True)

def slide_final():
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown(f'<div style="text-align:center;">'
                f'<div class="capa-titulo">Obrigado pela atenção!</div>'
                f'<p class="capa-sub">Lucas S. Cosendey — Universidade Estadual da Paraíba</p>'
                f'</div>', unsafe_allow_html=True)

SECOES_CONTEUDO = [
    ("sec-introducao", slide_introducao),
    ("sec-contextualizacao", slide_contextualizacao),
    ("sec-justificativa", slide_justificativa),
    ("sec-objetivos", slide_objetivos),
    ("sec-referencial", slide_referencial),
    ("sec-metodologia", slide_metodologia),
    ("sec-requisitos", slide_requisitos),
    ("sec-arquitetura", slide_arquitetura),
    ("sec-desenvolvimento", slide_desenvolvimento),
    ("sec-comparacao", slide_comparacao),
    ("sec-conclusao", slide_conclusao),
]

def slide_conteudo():
    global CURRENT_DELAY
    for i, (anchor, secao) in enumerate(SECOES_CONTEUDO):
        CURRENT_DELAY = min(i * 0.08, 0.6)
        secao(anchor=anchor)
        if i < len(SECOES_CONTEUDO) - 1:
            st.markdown("<br><hr><br>", unsafe_allow_html=True)
    CURRENT_DELAY = 0.0

SLIDES = [
    ("Capa", slide_capa),
    ("Sumário", slide_sumario),
    ("Conteúdo (Introdução → Conclusão)", slide_conteudo),
    ("Referências", slide_referencias),
    ("Encerramento", slide_final),
]

# ---------------------------------------------------------------- navegação
if "slide" not in st.session_state:
    st.session_state.slide = 0
if "nav_count" not in st.session_state:
    st.session_state.nav_count = 0

with st.sidebar:
    st.markdown("### 📑 Navegação")
    escolha = st.radio("Ir para o slide:", range(len(SLIDES)),
                       format_func=lambda i: f"{i+1:02d} — {SLIDES[i][0]}",
                       index=st.session_state.slide, label_visibility="collapsed")
    if escolha != st.session_state.slide:
        st.session_state.slide = escolha
        st.session_state.nav_count += 1
        st.session_state.scroll_to = None
        st.rerun()

# renderiza o slide atual
SLIDES[st.session_state.slide][1]()

# se a navegação pediu para rolar até um tópico específico (ex.: clique no Sumário)
_scroll_target = st.session_state.pop("scroll_to", None)
if _scroll_target:
    components.html(f"""
    <script>
        setTimeout(function() {{
            try {{
                var doc = window.parent.document;
                var el = doc.getElementById("{_scroll_target}");
                if (el) {{ el.scrollIntoView({{behavior: "smooth", block: "start"}}); }}
            }} catch (e) {{}}
        }}, 400);
    </script>
    """, height=0)

# barra inferior de navegação
st.markdown("<br><hr>", unsafe_allow_html=True)
c_prev, c_prog, c_next = st.columns([1, 4, 1])
with c_prev:
    if st.button("← Anterior", disabled=st.session_state.slide == 0, use_container_width=True):
        st.session_state.slide -= 1
        st.session_state.nav_count += 1
        st.rerun()
with c_prog:
    st.markdown(f'<div class="progresso">{st.session_state.slide + 1} / {len(SLIDES)} — '
                f'{SLIDES[st.session_state.slide][0]}</div>', unsafe_allow_html=True)
    st.progress((st.session_state.slide + 1) / len(SLIDES))
with c_next:
    if st.button("Próximo →", disabled=st.session_state.slide == len(SLIDES) - 1, use_container_width=True):
        st.session_state.slide += 1
        st.session_state.nav_count += 1
        st.rerun()
