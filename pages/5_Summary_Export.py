import streamlit as st
import sys, os
from datetime import datetime
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from utils.styles import inject_styles, sidebar_nav

st.set_page_config(page_title="Summary & Export | JET PMO", page_icon="📄", layout="wide")
inject_styles()
sidebar_nav()

st.markdown("""
<div class="hero" style="min-height:120px">
    <div class="hero-glow"></div><div class="hero-grid"></div><div class="hero-content" style="padding:1.4rem 2rem"><div class="hero-tag">📄 Summary & Export</div>
    <h1>Application <span>Summary</span></h1>
    <p>Review everything you have filled in, then export your application to PDF.</p>
</div>
</div>
""", unsafe_allow_html=True)

# ── Completeness check ─────────────────────────────────────────────────────────
fields = {
    "Problem: Context": st.session_state.get("ps_context", ""),
    "Problem: Core Problem": st.session_state.get("ps_problem", ""),
    "Problem: Evidence": st.session_state.get("ps_evidence", ""),
    "Solution: Description": st.session_state.get("sol_description", ""),
    "Solution: Achievements": st.session_state.get("sol_achieved", ""),
    "Solution: Differentiation": st.session_state.get("sol_differentiation", ""),
    "Team: Overview": st.session_state.get("team_overview", ""),
    "Business Model": st.session_state.get("bm_model", ""),
    "Business: Revenue": st.session_state.get("bm_revenue", ""),
    "Milestones: Objectives": st.session_state.get("mil_objectives", ""),
    "Milestones: Short-term": st.session_state.get("mil_short", ""),
    "Risk: Technical": st.session_state.get("risk_technical", ""),
    "Risk: Mitigation": st.session_state.get("risk_mitigation", ""),
}
filled = sum(1 for v in fields.values() if v.strip())
total = len(fields)
pct = int(filled / total * 100)

st.markdown(f"""
<div style='display:flex; justify-content:space-between; margin-bottom:0.3rem'>
    <span style='font-weight:600; font-size:0.9rem; color:#0a1628'>Application Completeness</span>
    <span style='font-size:0.85rem; color:#64748b'>{filled}/{total} fields filled · {pct}%</span>
</div>
<div class="progress-bar-wrap"><div class="progress-bar-fill" style="width:{pct}%"></div></div>
</div>
""", unsafe_allow_html=True)

if pct < 50:
    st.warning("⚠️ Your application is less than 50% complete. Return to the Guided Application to fill in more sections before exporting.")
elif pct < 80:
    st.info("📋 Your application is progressing well. Consider completing remaining sections for the strongest possible submission.")
else:
    st.success("✅ Your application looks comprehensive. Review the summary below and export when ready.")

# ── Project meta ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Project Details</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)
with col1:
    project_name = st.text_input("Project Name", placeholder="e.g. PeriCharge Phase 1", key="proj_name")
with col2:
    org_name = st.text_input("Organisation", placeholder="e.g. GreenFleet SA (Pty) Ltd", key="proj_org")
with col3:
    funding_ask = st.text_input("Funding Ask (R)", placeholder="e.g. 12,500,000", key="proj_funding")

trl_result = st.session_state.get("trl_result", None)

# ── Full summary ───────────────────────────────────────────────────────────────
def section_block(icon, title, content_dict):
    has_content = any(v.strip() for v in content_dict.values())
    st.markdown(f"""
    <div style='background:white; border:1px solid #e2eaf4; border-radius:12px; padding:1.3rem 1.5rem; margin-bottom:1rem; box-shadow:0 2px 8px rgba(0,0,0,0.04)'>
        <div style='font-family:"Syne",sans-serif; font-weight:700; font-size:1rem; color:#0a1628; margin-bottom:1rem'>{icon} {title}</div>
    """, unsafe_allow_html=True)
    if has_content:
        for label, value in content_dict.items():
            if value.strip():
                st.markdown(f"**{label}**")
                st.markdown(f"""<div style='background:#f8fafc; border-left:3px solid #22c55e; border-radius:0 8px 8px 0; padding:0.8rem 1rem; font-size:0.88rem; color:#334155; line-height:1.6; white-space:pre-wrap'>{value}</div>""", unsafe_allow_html=True)
    else:
        st.markdown("""<div style='color:#94a3b8; font-size:0.85rem; font-style:italic'>Not yet completed — return to the Guided Application.</div>""", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with st.expander("📌 Problem Statement", expanded=True):
    section_block("📌", "Problem Statement", {
        "Context & Background": st.session_state.get("ps_context", ""),
        "Core Problem": st.session_state.get("ps_problem", ""),
        "Evidence & Data": st.session_state.get("ps_evidence", ""),
        "Impact of Inaction": st.session_state.get("ps_impact", ""),
    })

with st.expander("💡 Solution & Differentiation"):
    section_block("💡", "Solution & Differentiation", {
        "Solution Description": st.session_state.get("sol_description", ""),
        "What You Have Achieved": st.session_state.get("sol_achieved", ""),
        "Differentiation from Market": st.session_state.get("sol_differentiation", ""),
        "Innovation & Scalability": st.session_state.get("sol_innovation", ""),
    })

with st.expander("👥 Team & Achievements"):
    section_block("👥", "Team & Achievements", {
        "Team Overview": st.session_state.get("team_overview", ""),
        "Key Achievements": st.session_state.get("team_achievements", ""),
        "Identified Gaps & Mitigation": st.session_state.get("team_gaps", ""),
    })

with st.expander("📊 Business Model & Plan"):
    section_block("📊", "Business Model & Plan", {
        "Business Model": st.session_state.get("bm_model", ""),
        "Revenue Streams & Unit Economics": st.session_state.get("bm_revenue", ""),
        "Target Customers & Market Size": st.session_state.get("bm_customers", ""),
        "Competitive Landscape": st.session_state.get("bm_competition", ""),
    })

with st.expander("🎯 Milestones & Objectives"):
    section_block("🎯", "Milestones & Objectives", {
        "Overall Objectives": st.session_state.get("mil_objectives", ""),
        "Short-term Milestones (0–12 months)": st.session_state.get("mil_short", ""),
        "Medium-term Milestones (1–3 years)": st.session_state.get("mil_medium", ""),
        "Key Performance Indicators": st.session_state.get("mil_kpis", ""),
    })

with st.expander("⚠️ Risk Register"):
    section_block("⚠️", "Risk Register", {
        "Technical Risks": st.session_state.get("risk_technical", ""),
        "Market / Demand Risks": st.session_state.get("risk_market", ""),
        "Regulatory / Policy Risks": st.session_state.get("risk_regulatory", ""),
        "Financial Risks": st.session_state.get("risk_financial", ""),
        "Overall Mitigation Strategy": st.session_state.get("risk_mitigation", ""),
    })

if trl_result:
    trl_names = {1:"Basic Principles",2:"Concept Formulated",3:"Experimental Proof",4:"Lab Validated",5:"Relevant Environment Validated",6:"Demonstrated",7:"Operational Prototype",8:"System Complete",9:"Operational & Proven"}
    with st.expander("🔬 TRL Assessment"):
        st.markdown(f"""
        <div style='background:white; border:1px solid #e2eaf4; border-radius:12px; padding:1.3rem; margin-bottom:1rem'>
            <div style='font-family:"Syne",sans-serif; font-weight:700; font-size:1rem; color:#0a1628; margin-bottom:0.5rem'>🔬 Technology Readiness Level</div>
            <div style='font-family:"Syne",sans-serif; font-size:2rem; font-weight:800; color:#0d3060'>TRL {trl_result}</div>
            <div style='color:#64748b; font-size:0.88rem'>{trl_names.get(trl_result,"")}</div>
        </div>
        """, unsafe_allow_html=True)

# ── PDF Export ─────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown('<div class="section-title">Export to PDF</div>', unsafe_allow_html=True)
st.caption("Click the button below to generate a formatted PDF of your application. Open or download it from the link that appears.")

if st.button("📄 Generate PDF Export", type="primary", use_container_width=False):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import cm
        from reportlab.lib import colors
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
        from reportlab.lib.enums import TA_LEFT, TA_CENTER
        import io

        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4,
                                 rightMargin=2*cm, leftMargin=2*cm,
                                 topMargin=2*cm, bottomMargin=2*cm)

        styles = getSampleStyleSheet()
        dark_blue = colors.HexColor("#0a1628")
        mid_blue = colors.HexColor("#0d3060")
        green = colors.HexColor("#16a34a")
        light_bg = colors.HexColor("#f8fafc")
        text_muted = colors.HexColor("#64748b")

        title_style = ParagraphStyle("Title", fontSize=22, fontName="Helvetica-Bold",
                                      textColor=dark_blue, spaceAfter=6, leading=26)
        subtitle_style = ParagraphStyle("Subtitle", fontSize=11, fontName="Helvetica",
                                         textColor=text_muted, spaceAfter=12)
        section_style = ParagraphStyle("Section", fontSize=13, fontName="Helvetica-Bold",
                                        textColor=mid_blue, spaceBefore=16, spaceAfter=6,
                                        borderPad=(0,0,4,0))
        label_style = ParagraphStyle("Label", fontSize=10, fontName="Helvetica-Bold",
                                      textColor=dark_blue, spaceBefore=8, spaceAfter=3)
        body_style = ParagraphStyle("Body", fontSize=9.5, fontName="Helvetica",
                                     textColor=colors.HexColor("#334155"),
                                     leading=14, spaceAfter=6)
        tag_style = ParagraphStyle("Tag", fontSize=8, fontName="Helvetica-Bold",
                                    textColor=green, spaceAfter=4)

        story = []

        # Cover
        story.append(Paragraph("⚡ JET PMO", tag_style))
        story.append(Spacer(1, 4))
        story.append(Paragraph(project_name or "Funding Application", title_style))
        story.append(Paragraph(org_name or "Organisation Name", subtitle_style))
        if funding_ask:
            story.append(Paragraph(f"Funding Ask: R {funding_ask}", subtitle_style))
        story.append(Paragraph(f"Generated: {datetime.now().strftime('%d %B %Y')}", subtitle_style))
        story.append(HRFlowable(width="100%", thickness=2, color=green, spaceAfter=16))

        def add_section(icon_title, content_dict):
            story.append(Paragraph(icon_title, section_style))
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#e2eaf4"), spaceAfter=8))
            has_content = False
            for label, value in content_dict.items():
                if value and value.strip():
                    story.append(Paragraph(label, label_style))
                    story.append(Paragraph(value.replace("\n", "<br/>"), body_style))
                    has_content = True
            if not has_content:
                story.append(Paragraph("Section not completed.", ParagraphStyle("Empty", fontSize=9, fontName="Helvetica",
                                         textColor=text_muted, spaceAfter=8)))

        add_section("1. Problem Statement", {
            "Context & Background": st.session_state.get("ps_context", ""),
            "Core Problem": st.session_state.get("ps_problem", ""),
            "Evidence & Data": st.session_state.get("ps_evidence", ""),
            "Impact of Inaction": st.session_state.get("ps_impact", ""),
        })
        add_section("2. Solution & Market Differentiation", {
            "Solution Description": st.session_state.get("sol_description", ""),
            "What We Have Achieved": st.session_state.get("sol_achieved", ""),
            "How We Are Better Than the Market": st.session_state.get("sol_differentiation", ""),
            "Innovation & Scalability": st.session_state.get("sol_innovation", ""),
        })
        add_section("3. Team & Achievements", {
            "Team Overview": st.session_state.get("team_overview", ""),
            "Key Achievements": st.session_state.get("team_achievements", ""),
            "Identified Gaps & Mitigation": st.session_state.get("team_gaps", ""),
        })
        add_section("4. Business Model & Plan", {
            "Business Model": st.session_state.get("bm_model", ""),
            "Revenue Streams & Unit Economics": st.session_state.get("bm_revenue", ""),
            "Target Customers & Market Size": st.session_state.get("bm_customers", ""),
            "Competitive Landscape": st.session_state.get("bm_competition", ""),
        })
        add_section("5. Milestones & Objectives", {
            "Overall Objectives": st.session_state.get("mil_objectives", ""),
            "Short-term Milestones (0–12 months)": st.session_state.get("mil_short", ""),
            "Medium-term Milestones (1–3 years)": st.session_state.get("mil_medium", ""),
            "Key Performance Indicators": st.session_state.get("mil_kpis", ""),
        })
        add_section("6. Risk Register", {
            "Technical Risks": st.session_state.get("risk_technical", ""),
            "Market / Demand Risks": st.session_state.get("risk_market", ""),
            "Regulatory / Policy Risks": st.session_state.get("risk_regulatory", ""),
            "Financial Risks": st.session_state.get("risk_financial", ""),
            "Overall Mitigation Strategy": st.session_state.get("risk_mitigation", ""),
        })

        if trl_result:
            trl_names = {1:"Basic Principles",2:"Concept Formulated",3:"Experimental Proof",4:"Lab Validated",
                         5:"Relevant Environment Validated",6:"Demonstrated",7:"Operational Prototype",
                         8:"System Complete",9:"Operational & Proven"}
            story.append(Paragraph("7. Technology Readiness Level", section_style))
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#e2eaf4"), spaceAfter=8))
            story.append(Paragraph(f"TRL {trl_result} — {trl_names.get(trl_result,'')}", body_style))

        # Footer
        story.append(Spacer(1, 20))
        story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#e2eaf4")))
        story.append(Spacer(1, 6))
        story.append(Paragraph("JET PMO Project Funding Assistant · New Energy Vehicles · Demo v1.0",
                                ParagraphStyle("Footer", fontSize=8, textColor=text_muted, alignment=TA_CENTER)))

        doc.build(story)
        pdf_bytes = buffer.getvalue()

        st.download_button(
            label="⬇️ Download PDF",
            data=pdf_bytes,
            file_name=f"JET_PMO_Application_{(project_name or 'Export').replace(' ','_')}_{datetime.now().strftime('%Y%m%d')}.pdf",
            mime="application/pdf",
            type="primary"
        )
        st.success("✅ PDF generated successfully! Click the download button above.")

    except ImportError:
        st.error("PDF generation requires the `reportlab` library. Run: `pip install reportlab`")
    except Exception as e:
        st.error(f"PDF generation error: {e}")
