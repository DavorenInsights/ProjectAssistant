import streamlit as st

st.set_page_config(
    page_title="JET PMO | NEV Funding Assistant",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

import sys, os
sys.path.append(os.path.dirname(__file__))
from utils.styles import inject_styles, sidebar_nav, EXAMPLE_PROJECTS, load_example

inject_styles()
sidebar_nav()

# ── Session state init ─────────────────────────────────────────────────────────
defaults = {
    "ps_context":"","ps_problem":"","ps_evidence":"","ps_impact":"",
    "sol_description":"","sol_achieved":"","sol_differentiation":"","sol_innovation":"",
    "team_overview":"","team_achievements":"","team_gaps":"",
    "bm_model":"","bm_revenue":"","bm_customers":"","bm_competition":"",
    "mil_objectives":"","mil_short":"","mil_medium":"","mil_kpis":"",
    "risk_technical":"","risk_market":"","risk_regulatory":"","risk_financial":"","risk_mitigation":"",
    "proj_name":"","proj_org":"","proj_funding":"","trl_result": None,
}
for k,v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Hero ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-glow"></div>
    <div class="hero-grid"></div>
    <div class="hero-content">
        <div class="hero-logo-area">
            <div class="jet-logo-badge">
                <span class="logo-jet">JET</span>
                <span class="logo-pmo">PMO</span>
            </div>
        </div>
        <div class="hero-text">
            <div class="hero-tag">⚡ New Energy Vehicles · South Africa</div>
            <h1>NEV Project<br><span>Funding Assistant</span></h1>
            <p>A structured tool to help NEV project teams build compelling, funder-ready applications — with TRL assessment, financing guidance, and PDF export.</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Live dashboard ─────────────────────────────────────────────────────────────
fields_check = {
    "ps_problem": st.session_state.get("ps_problem",""),
    "sol_description": st.session_state.get("sol_description",""),
    "team_overview": st.session_state.get("team_overview",""),
    "bm_model": st.session_state.get("bm_model",""),
    "mil_objectives": st.session_state.get("mil_objectives",""),
    "risk_technical": st.session_state.get("risk_technical",""),
}
sections_done = sum(1 for v in fields_check.values() if v.strip())
trl_val = st.session_state.get("trl_result", None)
proj_name = st.session_state.get("proj_name","") or "—"
trl_display = f"TRL {trl_val}" if trl_val else "Not assessed"
pct = int(sections_done / 6 * 100)

st.markdown(f"""
<div class="section-block fade-up">
    <div style="font-family:'Syne',sans-serif; font-weight:700; font-size:0.8rem; color:#5a8a9a; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.8rem">Your Session</div>
    <div class="stat-grid">
        <div class="stat-card">
            <div class="stat-value">{sections_done}/6</div>
            <div class="stat-label">Sections Started</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{pct}%</div>
            <div class="stat-label">Completion</div>
        </div>
        <div class="stat-card">
            <div class="stat-value" style="font-size:1.1rem; padding-top:0.3rem">{trl_display}</div>
            <div class="stat-label">Readiness Level</div>
        </div>
        <div class="stat-card">
            <div class="stat-value" style="font-size:1rem; padding-top:0.3rem; word-break:break-word">{proj_name[:14] + "…" if len(proj_name) > 14 else proj_name}</div>
            <div class="stat-label">Project Name</div>
        </div>
    </div>
    <div class="progress-bar-wrap"><div class="progress-bar-fill" style="width:{pct}%"></div></div>
</div>
""", unsafe_allow_html=True)

# ── Navigation tiles ───────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Where would you like to go?</div>', unsafe_allow_html=True)
st.markdown("""
<div class="holo-container">
    <div class="holo-tile" onclick="window.location.href='./Guided_Application'">
        <div class="tile-icon">📋</div>
        <span class="tile-label">Guided Application</span>
        <span class="tile-sub">Build your application section by section</span>
    </div>
    <div class="holo-tile" onclick="window.location.href='./TRL_Calculator'">
        <div class="tile-icon">🔬</div>
        <span class="tile-label">TRL Calculator</span>
        <span class="tile-sub">Assess your technology readiness</span>
    </div>
    <div class="holo-tile" onclick="window.location.href='./Financing_Options'">
        <div class="tile-icon">💰</div>
        <span class="tile-label">Financing Options</span>
        <span class="tile-sub">Grants, blended finance, DFI & more</span>
    </div>
    <div class="holo-tile" onclick="window.location.href='./Loan_Calculator'">
        <div class="tile-icon">🧮</div>
        <span class="tile-label">Loan Calculator</span>
        <span class="tile-sub">Model repayment & grant scenarios</span>
    </div>
    <div class="holo-tile" onclick="window.location.href='./Summary_Export'">
        <div class="tile-icon">📄</div>
        <span class="tile-label">Summary & Export</span>
        <span class="tile-sub">Review & download your PDF</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Streamlit button nav fallback
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("📋 Start / Continue Application", use_container_width=True, type="primary"):
        st.switch_page("pages/1_Guided_Application.py")
with col2:
    if st.button("🔬 TRL Calculator", use_container_width=True):
        st.switch_page("pages/2_TRL_Calculator.py")
with col3:
    if st.button("📄 Summary & Export", use_container_width=True):
        st.switch_page("pages/5_Summary_Export.py")

# ── Example projects ───────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Load an Example Project</div>', unsafe_allow_html=True)
st.markdown("""
<div style="font-size:0.83rem; color:#5a8a9a; margin-bottom:1rem; line-height:1.6">
Not sure how to fill in a section? Load one of these completed example projects to see what a strong JET/NEV application looks like — then edit it for your own project.
</div>
""", unsafe_allow_html=True)

ex_col1, ex_col2 = st.columns(2)

with ex_col1:
    ex = EXAMPLE_PROJECTS["peri_charge"]
    st.markdown(f"""
    <div class="example-card">
        <h4>{ex['label']}</h4>
        <p>{ex['description']}</p>
        <div class="ex-meta">
            <span class="badge badge-lime">TRL {ex['trl']}</span>
            <span class="badge badge-blue">R{ex['funding_ask'][:2]}M ask</span>
            <span class="badge badge-green">Infrastructure</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Load PeriCharge Example →", use_container_width=True, key="load_ex1"):
        load_example("peri_charge")
        st.success("✅ PeriCharge example loaded! Navigate to the Guided Application to view it.")

with ex_col2:
    ex2 = EXAMPLE_PROJECTS["nev_training"]
    st.markdown(f"""
    <div class="example-card">
        <h4>{ex2['label']}</h4>
        <p>{ex2['description']}</p>
        <div class="ex-meta">
            <span class="badge badge-lime">TRL {ex2['trl']}</span>
            <span class="badge badge-blue">R{ex2['funding_ask'][:1]}M ask</span>
            <span class="badge badge-green">Skills & Training</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Load NEV Skills Academy Example →", use_container_width=True, key="load_ex2"):
        load_example("nev_training")
        st.success("✅ NEV Skills Academy example loaded! Navigate to the Guided Application to view it.")

# ── About strip ────────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">About This Tool</div>', unsafe_allow_html=True)
col_a, col_b, col_c = st.columns(3)
for col, icon, title, text in [
    (col_a, "🎯", "Built for JET/NEV", "Designed specifically for projects under South Africa's Just Energy Transition Investment Plan 2023–2027, NEV portfolio."),
    (col_b, "🧭", "Guided & Structured", "Every section includes sub-prompts, tips, and real examples so you know exactly what funders want to see."),
    (col_c, "📤", "Export-Ready", "Everything you fill in compiles into a formatted PDF application ready to share with funders and DFIs."),
]:
    col.markdown(f"""
    <div class="section-block" style="text-align:center; padding:1.2rem">
        <div style="font-size:1.8rem; margin-bottom:0.5rem">{icon}</div>
        <div style="font-family:'Syne',sans-serif; font-weight:700; font-size:0.9rem; color:#c8d400; margin-bottom:0.4rem">{title}</div>
        <div style="font-size:0.8rem; color:#5a8a9a; line-height:1.6">{text}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="jet-footer">
    JET PMO · New Energy Vehicles · Project Funding Assistant · Demo v1.0 &nbsp;|&nbsp;
    justenergytransition.co.za
</div>
""", unsafe_allow_html=True)
