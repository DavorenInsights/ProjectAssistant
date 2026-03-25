import streamlit as st
import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from utils.styles import inject_styles, sidebar_nav

st.set_page_config(page_title="Financing Options | JET PMO", page_icon="💰", layout="wide")
inject_styles()
sidebar_nav()

st.markdown("""
<div class="hero" style="min-height:120px">
    <div class="hero-glow"></div><div class="hero-grid"></div><div class="hero-content" style="padding:1.4rem 2rem"><div class="hero-tag">💰 Financing Options Explorer</div>
    <h1>Understanding Your <span>Financing Options</span></h1>
    <p>Different project stages require different financing instruments. Use this guide to understand which options are available, how they work, and when to use them for NEV and JET projects in South Africa.</p>
</div>
</div>
""", unsafe_allow_html=True)

# ── Filter by TRL ──────────────────────────────────────────────────────────────
trl = st.session_state.get("trl_result", None)
if trl:
    st.success(f"🔬 Your TRL is **{trl}**. Recommended instruments are highlighted below.")

# ── Financing cards data ───────────────────────────────────────────────────────
instruments = [
    {
        "icon": "🏛️",
        "name": "Government Grants",
        "subtitle": "Non-repayable public funding",
        "badge": "badge-green",
        "badge_text": "Non-repayable",
        "trl_range": (1, 6),
        "what": "Direct funding from government departments or state-owned entities that does not need to be repaid. In SA, key sources include the Department of Science & Innovation (DSI), NRF, SEFA, IDC Innovation Fund, and JETP-aligned programmes.",
        "when": "Best for early-stage R&D, pilot projects, and demonstration projects. Not available for purely commercial activities.",
        "pros": ["Non-repayable — no dilution or debt", "Often includes technical assistance", "Signals government support to other funders"],
        "cons": ["Highly competitive and slow to access", "Often project-specific with strict reporting", "May cover only a portion of costs"],
        "sa_sources": ["DSI Technology Innovation Agency (TIA)", "NRF / CSIR collaboration grants", "SEFA Innovation Fund", "dtic incentive programmes (12I, 12J)", "IDC Green Industries", "JETP Investment Plan grants"],
    },
    {
        "icon": "🤝",
        "name": "Concessional Finance",
        "subtitle": "Below-market-rate loans",
        "badge": "badge-blue",
        "badge_text": "Repayable — below market rate",
        "trl_range": (4, 8),
        "what": "Loans provided at interest rates below commercial market rates, often with extended repayment periods or grace periods. Typically offered by Development Finance Institutions (DFIs) like DBSA, IDC, or the World Bank Group.",
        "when": "Ideal for projects that are too risky for commercial banks but have demonstrated viability. Often bridges the gap between grants and commercial debt.",
        "pros": ["Lower interest cost than commercial debt", "Longer tenors (5–20 years typical)", "Can include technical assistance components", "May include equity kicker or convertible features"],
        "cons": ["Still requires repayment — cash flow planning essential", "Requires bankable feasibility study", "Due diligence process can take 6–18 months"],
        "sa_sources": ["DBSA Green Finance Facility", "IDC (Industrial Development Corporation)", "SEFA (Small Enterprise Finance Agency)", "NEF (National Empowerment Fund)", "World Bank / IFC concessional windows", "AFDB Concessional Finance"],
    },
    {
        "icon": "🔀",
        "name": "Blended Finance",
        "subtitle": "Combining concessional + commercial capital",
        "badge": "badge-blue",
        "badge_text": "Mixed structure",
        "trl_range": (5, 8),
        "what": "Blended finance combines concessional (subsidised) capital from public or philanthropic sources with commercial capital to de-risk investments for private investors. Common structures include first-loss tranches, guarantees, and subordinated debt.",
        "when": "Used when a project is commercially viable but perceived as too risky for private capital alone — common in emerging markets and new technology areas like EVs and clean energy.",
        "pros": ["Unlocks private capital at scale", "First-loss protection reduces private investor risk", "Can structure for multiple investors", "Well-suited to JET/NEV projects in SA"],
        "cons": ["Complex to structure — requires specialist advisors", "Multiple parties with different requirements", "Longer transaction time"],
        "sa_sources": ["DBSA Blended Finance Facility", "GreenCape Capital Access Programme", "African Blended Finance Association (ABFA) members", "Climate Finance Innovation Lab (CFIL)", "Just Energy Transition Partnership (JETP) investment plan", "Convergence Blended Finance Network"],
    },
    {
        "icon": "🌍",
        "name": "DFI Project Finance",
        "subtitle": "Development Finance Institution loans",
        "badge": "badge-blue",
        "badge_text": "Repayable — structured",
        "trl_range": (6, 9),
        "what": "Large-scale structured loans from Development Finance Institutions (DFIs) secured against project cash flows rather than balance sheet assets. Common in infrastructure and energy projects.",
        "when": "For larger projects (typically R50M+) with bankable cash flow projections, offtake agreements or contracts, and proven technology.",
        "pros": ["Can finance large capital requirements", "Non-recourse (secured on project, not company)", "DFI stamp of approval signals credibility", "Often includes technical assistance"],
        "cons": ["Requires extensive due diligence and documentation", "Minimum project sizes typically R50M+", "Can take 12–24 months to close", "Requires independent technical advisor (ITA)"],
        "sa_sources": ["DBSA (Development Bank of Southern Africa)", "IDC (Industrial Development Corporation)", "IFC (International Finance Corporation)", "AfDB (African Development Bank)", "AIIB (Asian Infrastructure Investment Bank)", "Proparco / KfW / FMO"],
    },
    {
        "icon": "💡",
        "name": "Impact & Climate Investors",
        "subtitle": "Equity from mission-aligned investors",
        "badge": "badge-amber",
        "badge_text": "Equity — dilutive",
        "trl_range": (4, 9),
        "what": "Equity investment from investors who prioritise both financial returns and measurable environmental or social impact. Includes impact venture capital, climate tech funds, and family offices with ESG mandates.",
        "when": "For companies (not just projects) seeking growth capital with investors who understand the JET/NEV space and accept longer return horizons.",
        "pros": ["No repayment obligation", "Investors may bring strategic value and networks", "Mission-aligned investors are patient capital", "Can enable follow-on fundraising"],
        "cons": ["Dilutive — you give up equity/ownership", "Investors will require governance and board seats", "Return expectations (IRR 15–25% typical)", "Requires investment-ready business (audited accounts, etc.)"],
        "sa_sources": ["Edge Growth", "Rethink Capital", "Climate Fund Managers (REPP, CRAFT)", "4Di Capital", "Knife Capital", "Endeavor South Africa portfolio", "Seedstars Africa", "Shell Foundation"],
    },
    {
        "icon": "🌿",
        "name": "Green Bonds",
        "subtitle": "Capital market debt for green projects",
        "badge": "badge-green",
        "badge_text": "Repayable — capital markets",
        "trl_range": (7, 9),
        "what": "Debt instruments issued in capital markets where proceeds are ring-fenced for green or climate-positive projects. Must meet international standards (ICMA Green Bond Principles or CBI certification).",
        "when": "For large, commercially mature projects or companies with a track record. Minimum size typically R500M+ to justify issuance costs. Common for utilities, municipalities, and large corporates.",
        "pros": ["Access to large pools of institutional capital", "Potentially lower interest rate ('greenium')", "Strong ESG signalling and branding", "Investor base diversification"],
        "cons": ["High issuance costs and compliance requirements", "Only suitable for larger projects (R500M+)", "Requires green verification / certification", "Ongoing reporting obligations"],
        "sa_sources": ["JSE Sustainability Segment", "Standard Bank Green Bond", "Nedbank Green Savings Bond", "Climate Bonds Initiative (CBI) certified issuers", "DBSA Green Bond Programme"],
    },
    {
        "icon": "🏦",
        "name": "Commercial Bank Debt",
        "subtitle": "Standard business loans",
        "badge": "badge-amber",
        "badge_text": "Repayable — market rate",
        "trl_range": (7, 9),
        "what": "Standard loans from commercial banks at market interest rates. Typically secured against assets or balance sheet. Most accessible once a business has a track record and audited financials.",
        "when": "For commercially proven, revenue-generating projects or businesses. Often used for working capital, asset finance, or expansion once risk is de-risked by earlier-stage funders.",
        "pros": ["Widely available", "Simple to structure", "No equity dilution"],
        "cons": ["Market interest rates (Prime + 2–5%)", "Requires collateral or strong balance sheet", "Short to medium tenors (1–7 years typical)", "Not available for early-stage projects"],
        "sa_sources": ["Standard Bank Business", "ABSA Commercial Banking", "FNB Business", "Nedbank Commercial", "Investec Growth & Acquisition Finance"],
    },
    {
        "icon": "🌱",
        "name": "Carbon Finance",
        "subtitle": "Revenue from carbon credits",
        "badge": "badge-green",
        "badge_text": "Revenue stream",
        "trl_range": (6, 9),
        "what": "Revenue generated from the sale of verified carbon credits (voluntary or compliance markets). EV charging and NEV projects can generate credits by displacing fossil fuel emissions.",
        "when": "Can supplement other financing or be used as collateral for loans. Requires emissions measurement, verification, and certification (e.g. Gold Standard, Verra VCS).",
        "pros": ["Additional revenue stream that can improve project economics", "Can be used as 'green' collateral for loans", "Growing voluntary market demand globally"],
        "cons": ["Revenue is variable (carbon price fluctuates)", "Verification and certification takes 12–24 months", "Requires robust MRV (monitoring, reporting, verification) system", "Not a primary funding source — supplementary only"],
        "sa_sources": ["South African Carbon Tax (compliance credits)", "Gold Standard / Verra VCS (voluntary market)", "AfDB Carbon Market Programme", "Climate Finance Group Africa"],
    },
]

# ── Display instruments ────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Financing Instruments</div>', unsafe_allow_html=True)

filter_trl = st.checkbox("🔬 Show only instruments suitable for my TRL", value=False,
                          disabled=(trl is None),
                          help="Enable after completing the TRL Calculator")

for inst in instruments:
    trl_lo, trl_hi = inst["trl_range"]
    is_suitable = trl is not None and trl_lo <= trl <= trl_hi
    is_hidden = filter_trl and not is_suitable

    if is_hidden:
        continue

    border_color = "#22c55e" if is_suitable else "#e2eaf4"
    bg = "#f0fdf4" if is_suitable else "white"
    suitable_tag = '<span class="badge badge-green" style="margin-left:0.5rem; font-size:0.7rem">✓ Suitable for your TRL</span>' if is_suitable else ""

    with st.expander(f"{inst['icon']} {inst['name']} — {inst['subtitle']} {suitable_tag if is_suitable else ''}"):
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(f"""
            <span class="badge {inst['badge']}">{inst['badge_text']}</span>
            <span style='font-size:0.8rem; color:#64748b; margin-left:0.8rem'>TRL {trl_lo}–{trl_hi}</span>
            """, unsafe_allow_html=True)
            st.markdown(f"**What it is:** {inst['what']}")
            st.markdown(f"**When to use it:** {inst['when']}")

            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**✅ Advantages**")
                for p in inst["pros"]:
                    st.markdown(f"- {p}")
            with c2:
                st.markdown("**⚠️ Considerations**")
                for c in inst["cons"]:
                    st.markdown(f"- {c}")

        with col2:
            st.markdown("**🇿🇦 SA Sources & Funders**")
            for s in inst["sa_sources"]:
                st.markdown(f"- {s}")

st.markdown("---")

# ── Financing stage guide ──────────────────────────────────────────────────────
st.markdown('<div class="section-title">Financing by Project Stage</div>', unsafe_allow_html=True)
st.caption("Most NEV projects require a combination of instruments that evolves over time. Here's a typical financing journey:")

stages = [
    ("🔬 R&D / Concept (TRL 1–3)", "#fee2e2", "#991b1b", "Grants, university partnerships, bootstrapping. Focus: prove the concept, generate IP."),
    ("🧪 Prototype / Pilot (TRL 4–6)", "#fef3c7", "#92400e", "Grants + concessional loans + impact equity. Focus: demonstrate in real conditions, build data."),
    ("🚀 Early Commercial (TRL 7–8)", "#dbeafe", "#1e40af", "Blended finance + DFI debt + equity raise. Focus: first commercial deployments, prove unit economics."),
    ("📈 Scale-up (TRL 9)", "#dcfce7", "#166534", "Commercial debt + green bonds + carbon finance. Focus: rapid scale, optimise capital stack."),
]

cols = st.columns(4)
for col, (stage, bg, text, desc) in zip(cols, stages):
    col.markdown(f"""
    <div style='background:{bg}; border-radius:10px; padding:1rem; height:100%'>
        <div style='font-family:"Syne",sans-serif; font-weight:700; font-size:0.88rem; color:{text}; margin-bottom:0.5rem'>{stage}</div>
        <div style='font-size:0.8rem; color:{text}; line-height:1.5'>{desc}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
col1, col2 = st.columns(2)
with col1:
    if st.button("🧮 Open Loan & Payback Calculator", use_container_width=True, type="primary"):
        st.switch_page("pages/4_Loan_Calculator.py")
with col2:
    if st.button("📋 Back to Application", use_container_width=True):
        st.switch_page("pages/1_Guided_Application.py")
