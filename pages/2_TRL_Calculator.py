import streamlit as st
import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from utils.styles import inject_styles, sidebar_nav

st.set_page_config(page_title="TRL Calculator | JET PMO", page_icon="🔬", layout="wide")
inject_styles()
sidebar_nav()

st.markdown("""
<div class="hero" style="min-height:120px">
    <div class="hero-glow"></div><div class="hero-grid"></div><div class="hero-content" style="padding:1.4rem 2rem"><div class="hero-tag">🔬 Readiness Assessment</div>
    <h1>Technology Readiness <span>Level Calculator</span></h1>
    <p>Answer the questions below to determine your TRL (1–9). Your result will guide you to the most appropriate financing instruments for your stage.</p>
</div>
</div>
""", unsafe_allow_html=True)

# ── TRL definitions ────────────────────────────────────────────────────────────
TRL_INFO = {
    1: ("Basic Principles Observed", "You have identified a scientific or engineering principle that could be exploited. Idea stage only.", "badge-red", "Concept / Research"),
    2: ("Technology Concept Formulated", "You have a concept and some initial research but no experimental proof yet.", "badge-red", "Concept / Research"),
    3: ("Experimental Proof of Concept", "Laboratory experiments confirm the basic concept. First prototype components tested in isolation.", "badge-amber", "R&D / Prototype"),
    4: ("Technology Validated in Lab", "Components integrated and tested in a controlled laboratory environment.", "badge-amber", "R&D / Prototype"),
    5: ("Technology Validated in Relevant Environment", "Prototype tested in a simulated or relevant operational environment (not yet real-world).", "badge-amber", "Pilot Ready"),
    6: ("Technology Demonstrated in Relevant Environment", "Prototype demonstrated at meaningful scale in a relevant environment. Near-final form.", "badge-blue", "Pilot / Demo"),
    7: ("System Prototype Demonstrated in Operational Environment", "Prototype demonstrated in real-world conditions. Performance data collected.", "badge-blue", "Pilot / Demo"),
    8: ("System Complete and Qualified", "Technology is proven to work in final form. Ready for commercial deployment.", "badge-green", "Commercial Ready"),
    9: ("Actual System Proven in Operational Environment", "Technology is fully mature, commercially deployed, and proven at scale.", "badge-green", "Commercial Scale"),
}

FUNDING_BY_TRL = {
    (1,2): {
        "suitable": ["Government R&D Grants (DSI, NRF)", "University / Research partnerships", "Innovation Hub incubation"],
        "avoid": ["Commercial debt", "Equity investment", "Blended finance facilities"],
        "note": "At this stage, funding is primarily public grants or research partnerships. Investors typically do not engage until TRL 3+."
    },
    (3,4): {
        "suitable": ["R&D Grants (SEFA, IDC Innovation)", "Angel investors", "Technology Development Fund", "CSIR / SANEDI partnerships"],
        "avoid": ["Commercial bank debt", "Green bonds", "DFI project finance"],
        "note": "Early-stage grants and angel capital are appropriate. Begin building your IP and pilot data — this is what future funders will want to see."
    },
    (5,6): {
        "suitable": ["Pilot / demonstration grants", "Concessional loans (IDC, DBSA)", "Impact investors", "Blended finance (first-loss capital)", "JETP pilot funding"],
        "avoid": ["Commercial bank debt at scale", "Green bonds"],
        "note": "You are ready for pilot funding and early-stage concessional finance. JETP and DFI pilot windows are accessible at TRL 5–6. Focus on generating real-world performance data."
    },
    (7,8): {
        "suitable": ["Blended finance facilities", "DFI project finance (DBSA, IDC)", "Green bonds", "Climate finance (GCF, GEF)", "Equity (Series A/B)", "Concessional debt"],
        "avoid": ["Pure grant funding (reserved for earlier stages)"],
        "note": "You are entering commercial deployment territory. DFI project finance and blended finance structures are now fully accessible. Prepare a bankable feasibility study."
    },
    (9,9): {
        "suitable": ["Commercial bank debt", "Green bonds", "Corporate bonds", "Equity / institutional investment", "Carbon finance", "Export credit"],
        "avoid": [],
        "note": "At full commercial maturity, the full range of financing is available. Focus on optimising your capital stack — combining debt, equity, and carbon finance to minimise WACC."
    },
}

def get_funding_for_trl(trl):
    for (lo, hi), info in FUNDING_BY_TRL.items():
        if lo <= trl <= hi:
            return info
    return FUNDING_BY_TRL[(9,9)]

# ── Questions ──────────────────────────────────────────────────────────────────
questions = [
    {
        "id": "q1",
        "text": "Has your core technology concept been scientifically or technically defined?",
        "options": ["No — still exploring the idea", "Yes — we have a clear concept on paper", "Yes — and we have done initial literature/market research to support it"],
        "scores": [0, 1, 2]
    },
    {
        "id": "q2",
        "text": "Have you built and tested any physical components or prototypes?",
        "options": ["No — no hardware or code built yet", "Yes — basic components tested in a lab", "Yes — integrated prototype tested in a lab"],
        "scores": [0, 2, 4]
    },
    {
        "id": "q3",
        "text": "Has your technology been tested outside of a lab?",
        "options": ["No — lab only", "Yes — simulated real-world environment (e.g. test track, controlled site)", "Yes — tested in actual real-world conditions"],
        "scores": [0, 2, 4]
    },
    {
        "id": "q4",
        "text": "How would you describe your current prototype?",
        "options": ["No prototype exists", "Early-stage / proof-of-concept prototype", "Near-final prototype (form close to commercial product)", "Final production-ready product"],
        "scores": [0, 1, 3, 5]
    },
    {
        "id": "q5",
        "text": "Do you have performance data from real-world or operational testing?",
        "options": ["No data collected yet", "Some data from controlled tests", "Solid data from real-world pilot", "Extensive commercial deployment data"],
        "scores": [0, 1, 3, 5]
    },
    {
        "id": "q6",
        "text": "Have paying customers or partners used your technology?",
        "options": ["No", "Yes — in a controlled pilot/trial (no commercial terms)", "Yes — paying pilot customers", "Yes — multiple paying customers at commercial scale"],
        "scores": [0, 1, 3, 5]
    },
    {
        "id": "q7",
        "text": "How mature is your manufacturing or production process?",
        "options": ["Not defined yet", "Concept only", "Partially developed / small batch possible", "Fully developed and scalable"],
        "scores": [0, 1, 2, 4]
    },
    {
        "id": "q8",
        "text": "Have you obtained any relevant regulatory approvals, certifications, or permits?",
        "options": ["None obtained or applied for", "Applications in progress", "Some approvals obtained", "All required approvals in place"],
        "scores": [0, 1, 2, 3]
    },
    {
        "id": "q9",
        "text": "What is the status of your intellectual property (IP)?",
        "options": ["No IP developed or protected", "IP identified but not protected", "Patent applied or provisional filed", "Patent granted or trade secret secured"],
        "scores": [0, 1, 2, 3]
    },
    {
        "id": "q10",
        "text": "Have you demonstrated financial viability (e.g. revenue, offtake agreements, LOIs)?",
        "options": ["No financial signals yet", "Informal interest from potential customers", "Letters of Intent (LOIs) or pilot contracts signed", "Revenue-generating with demonstrated unit economics"],
        "scores": [0, 1, 3, 5]
    },
]

MAX_SCORE = sum(max(q["scores"]) for q in questions)  # 40

def score_to_trl(score):
    pct = score / MAX_SCORE
    if pct < 0.08: return 1
    elif pct < 0.18: return 2
    elif pct < 0.28: return 3
    elif pct < 0.38: return 4
    elif pct < 0.50: return 5
    elif pct < 0.62: return 6
    elif pct < 0.74: return 7
    elif pct < 0.87: return 8
    else: return 9

# ── Form ───────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Answer the questions below</div>', unsafe_allow_html=True)
st.caption("Select the option that best describes your project's current state. Be honest — an accurate TRL is more valuable than an optimistic one.")

responses = {}
for i, q in enumerate(questions):
    with st.container():
        st.markdown(f"""
        <div style='background:white; border:1px solid #e2eaf4; border-radius:10px; padding:1rem 1.2rem; margin-bottom:0.8rem'>
            <div style='font-size:0.78rem; font-weight:600; color:#64748b; text-transform:uppercase; letter-spacing:0.08em'>Question {i+1} of {len(questions)}</div>
            <div style='font-family:"Syne",sans-serif; font-weight:700; color:#0a1628; font-size:0.95rem; margin:0.3rem 0 0'>{q["text"]}</div>
        </div>
        """, unsafe_allow_html=True)
        responses[q["id"]] = st.radio(
            q["text"], options=q["options"],
            index=None, label_visibility="collapsed", key=f"trl_{q['id']}"
        )
        st.markdown("")

# ── Calculate ──────────────────────────────────────────────────────────────────
answered = [r for r in responses.values() if r is not None]
answered_count = len(answered)

if answered_count > 0:
    pct_done = int((answered_count / len(questions)) * 100)
    st.markdown(f"""
    <div style='display:flex; justify-content:space-between; margin-bottom:0.3rem'>
        <span style='font-size:0.82rem; color:#64748b'>{answered_count}/{len(questions)} questions answered</span>
        <span style='font-size:0.82rem; color:#0a1628; font-weight:600'>{pct_done}%</span>
    </div>
    <div class="progress-bar-wrap"><div class="progress-bar-fill" style="width:{pct_done}%"></div></div>
    """, unsafe_allow_html=True)

if st.button("🔬 Calculate My TRL", type="primary", use_container_width=False):
    if answered_count < len(questions):
        st.warning(f"Please answer all {len(questions)} questions before calculating. You have answered {answered_count}.")
    else:
        total_score = 0
        for q in questions:
            answer = responses[q["id"]]
            idx = q["options"].index(answer)
            total_score += q["scores"][idx]

        trl = score_to_trl(total_score)
        st.session_state["trl_result"] = trl
        st.session_state["trl_score"] = total_score

        title, desc, badge_class, stage = TRL_INFO[trl]
        funding_info = get_funding_for_trl(trl)

        st.markdown(f"""
        <div style='background:linear-gradient(135deg,#0a1628,#0d3060,#0a4a2e); border-radius:14px; padding:2rem; margin:1.5rem 0'>
            <div style='color:#4ade80; font-size:0.75rem; font-weight:600; text-transform:uppercase; letter-spacing:0.1em'>Your Result</div>
            <div style='font-family:"Syne",sans-serif; font-size:3rem; font-weight:800; color:white; line-height:1'>TRL {trl}</div>
            <div style='font-family:"Syne",sans-serif; font-size:1.2rem; font-weight:700; color:#e0eaff; margin:0.4rem 0 0.6rem'>{title}</div>
            <div style='color:#94b4d4; font-size:0.88rem; line-height:1.6'>{desc}</div>
            <div style='margin-top:0.8rem'>
                <span class="badge {badge_class}" style='font-size:0.8rem'>{stage}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**✅ Suitable funding instruments for your TRL:**")
            for item in funding_info["suitable"]:
                st.markdown(f"- {item}")

        with col2:
            if funding_info["avoid"]:
                st.markdown("**⚠️ Less suitable at this stage:**")
                for item in funding_info["avoid"]:
                    st.markdown(f"- {item}")

        st.info(f"💡 **Funder guidance:** {funding_info['note']}")

        # TRL progression visual
        st.markdown('<div class="section-title">TRL Progression</div>', unsafe_allow_html=True)
        cols = st.columns(9)
        for i, col in enumerate(cols):
            level = i + 1
            _, _, badge, stage_lbl = TRL_INFO[level]
            if level == trl:
                col.markdown(f"""
                <div style='background:#0d3060; border:2px solid #22c55e; border-radius:10px; padding:0.6rem 0.3rem; text-align:center'>
                    <div style='font-family:"Syne",sans-serif; font-size:1.3rem; font-weight:800; color:#4ade80'>TRL {level}</div>
                    <div style='font-size:0.65rem; color:#94b4d4; line-height:1.3'>{TRL_INFO[level][0]}</div>
                </div>
                """, unsafe_allow_html=True)
            elif level < trl:
                col.markdown(f"""
                <div style='background:#f0fdf4; border:1px solid #bbf7d0; border-radius:10px; padding:0.6rem 0.3rem; text-align:center'>
                    <div style='font-family:"Syne",sans-serif; font-size:1.3rem; font-weight:800; color:#166534'>TRL {level}</div>
                    <div style='font-size:0.65rem; color:#166534; line-height:1.3'>{TRL_INFO[level][0]}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                col.markdown(f"""
                <div style='background:#f8fafc; border:1px solid #e2eaf4; border-radius:10px; padding:0.6rem 0.3rem; text-align:center'>
                    <div style='font-family:"Syne",sans-serif; font-size:1.3rem; font-weight:800; color:#cbd5e1'>TRL {level}</div>
                    <div style='font-size:0.65rem; color:#cbd5e1; line-height:1.3'>{TRL_INFO[level][0]}</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("---")
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("💰 Explore Financing Options", use_container_width=True, type="primary"):
                st.switch_page("pages/3_Financing_Options.py")
        with col_b:
            if st.button("📋 Back to Application", use_container_width=True):
                st.switch_page("pages/1_Guided_Application.py")
