"""
Veterinary Clinical Decision Support System
Main Streamlit Application
"""

import streamlit as st
from knowledge.knowledge_base import CATEGORIES
from rules.reasoning_engine import (
    get_symptoms_for_category,
    match_conditions,
    get_overall_urgency,
    generate_explanation
)
from ui.components import (
    inject_styles,
    show_header,
    urgency_badge,
    show_condition_card
)

# Page configuration
st.set_page_config(
    page_title="Vet-CDSS | Veterinary Decision Support",
    page_icon="🐾",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load styles and common UI
inject_styles()
show_header()


def main():
    # ========== Step 1: Category Selection ==========
    st.subheader("1. Select Pet Category")
    category = st.radio(
        "Choose the type of pet:",
        options=list(CATEGORIES.keys()),
        horizontal=True,
        label_visibility="collapsed"
    )
    st.caption(CATEGORIES[category]["description"])

    # ========== Step 2: Symptom Selection ==========
    st.subheader("2. Select Observed Symptoms")
    symptoms = get_symptoms_for_category(category)

    if not symptoms:
        st.warning("No symptoms defined for this category yet.")
        return

    selected_ids = []
    cols = st.columns(2)
    for idx, symptom in enumerate(symptoms):
        with cols[idx % 2]:
            checked = st.checkbox(
                f"**{symptom['name']}**",
                key=f"sym_{category}_{symptom['id']}",
                help=symptom["description"]
            )
            if checked:
                selected_ids.append(symptom["id"])

    # ========== Analyze Button ==========
    st.divider()
    analyze = st.button("🔍 Analyze Symptoms", type="primary", use_container_width=True)

    if analyze:
        if not selected_ids:
            st.warning("Please select at least one symptom.")
            return

        # Run reasoning engine
        matched = match_conditions(category, selected_ids)
        overall_urgency = get_overall_urgency(matched)
        explanation = generate_explanation(category, selected_ids, matched)

        # ========== Results ==========
        st.subheader("3. Results")

        st.markdown("**Overall Assessment:**")
        st.markdown(urgency_badge(overall_urgency), unsafe_allow_html=True)

        if overall_urgency == "Emergency":
            st.error("🚨 This may be an emergency situation. Contact a veterinarian or emergency clinic immediately.")
        elif overall_urgency == "Urgent":
            st.warning("⚠️ Veterinary attention is recommended today / as soon as possible.")

        st.divider()

        # Explanation
        with st.expander("🧠 Reasoning Explanation (KRR)", expanded=True):
            st.markdown(explanation)

        # Matched conditions
        if matched:
            st.markdown("### Possible Conditions")
            for m in matched:
                show_condition_card(m)
        else:
            st.info("No specific conditions matched strongly. Please monitor your pet and consult a veterinarian if symptoms persist or worsen.")

        st.caption("Disclaimer: This tool provides general educational guidance only. It cannot diagnose your pet. Always seek professional veterinary advice for health concerns.")


if __name__ == "__main__":
    main()
