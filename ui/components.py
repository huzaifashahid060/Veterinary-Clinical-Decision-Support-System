"""
Reusable UI components for Vet-CDSS
"""

import streamlit as st
from ui.styles import CUSTOM_CSS


def inject_styles():
    """Load custom CSS"""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def show_header():
    """Main page header"""
    st.markdown('<div class="main-header">🐾 Veterinary Clinical Decision Support System</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Knowledge Representation & Reasoning based symptom checker for pets</div>', unsafe_allow_html=True)
    st.info("This is a decision **support** tool, not a replacement for professional veterinary care. "
            "When in doubt, always contact a veterinarian or emergency clinic.")


def urgency_badge(urgency: str) -> str:
    """Return HTML badge for urgency level"""
    if urgency == "Emergency":
        return f'<span class="urgency-emergency">🚨 {urgency}</span>'
    elif urgency == "Urgent":
        return f'<span class="urgency-urgent">⚠️ {urgency}</span>'
    else:
        return f'<span class="urgency-monitor">ℹ️ {urgency}</span>'


def show_condition_card(condition: dict):
    """Display one matched condition with advice"""
    st.markdown(f"""
    <div class="condition-card">
        <h4>{condition['name']} &nbsp; {urgency_badge(condition['urgency'])}</h4>
        <p>{condition['description']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**Advice:**")
    st.markdown(f'<div class="advice-box">{condition["advice"]}</div>', unsafe_allow_html=True)

    if condition.get("red_flags"):
        st.markdown("**Red flag signs – seek help faster if you see these:**")
        for flag in condition["red_flags"]:
            st.markdown(f'<span class="red-flag">• {flag}</span>', unsafe_allow_html=True)

    st.markdown("---")
