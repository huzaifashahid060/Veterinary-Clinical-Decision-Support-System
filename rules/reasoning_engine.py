"""
Rule-based Reasoning Engine for Vet-CDSS
Classic Knowledge Representation & Reasoning approach using explicit IF-THEN style matching.
"""

from knowledge.knowledge_base import CONDITIONS, URGENCY_ORDER, SYMPTOMS


def get_symptoms_for_category(category: str):
    """Return list of symptoms available for a given pet category."""
    return SYMPTOMS.get(category, [])


def match_conditions(category: str, selected_symptom_ids: list[str]) -> list[dict]:
    """
    Core reasoning function.
    Matches selected symptoms against the knowledge base of conditions
    using simple but transparent scoring and rule-like logic.
    """
    if not selected_symptom_ids:
        return []

    selected_set = set(selected_symptom_ids)
    results = []

    for cond_id, cond in CONDITIONS.items():
        # Only consider conditions relevant to this category
        if category not in cond["categories"]:
            continue

        key_syms = set(cond["key_symptoms"])
        matched = key_syms.intersection(selected_set)

        if not matched:
            continue

        # Simple scoring: how many key symptoms matched
        match_count = len(matched)
        total_key = len(key_syms)
        score = match_count / total_key if total_key > 0 else 0

        # Boost score if high-weight symptoms are present
        # (e.g. egg_binding or difficulty_breathing should dominate)
        high_weight_boost = 0
        for sid in matched:
            # Find weight from the symptoms list
            for s in SYMPTOMS.get(category, []):
                if s["id"] == sid and s["weight"] >= 4:
                    high_weight_boost += 0.25
                    break

        final_score = min(1.0, score + high_weight_boost)

        results.append({
            "id": cond_id,
            "name": cond["name"],
            "urgency": cond["urgency"],
            "description": cond["description"],
            "advice": cond["advice"],
            "red_flags": cond.get("red_flags", []),
            "matched_symptoms": list(matched),
            "score": round(final_score, 2),
            "match_count": match_count
        })

    # Sort by urgency first, then by score
    results.sort(key=lambda x: (URGENCY_ORDER.get(x["urgency"], 99), -x["score"]))

    return results


def get_overall_urgency(matched_conditions: list[dict]) -> str:
    """Return the highest urgency level from the matched conditions."""
    if not matched_conditions:
        return "Unknown"

    urgencies = [c["urgency"] for c in matched_conditions]
    for level in ["Emergency", "Urgent", "Monitor to Urgent", "Monitor", "Home Care"]:
        if level in urgencies:
            return level
    return "Monitor"


def generate_explanation(category: str, selected_symptom_ids: list[str], matched: list[dict]) -> str:
    """
    Generate a simple natural-language explanation of the reasoning.
    This supports the 'explainable AI' aspect of KRR systems.
    """
    if not matched:
        return ("No strong matches found in the current knowledge base for the selected symptoms. "
                "This does not mean the pet is healthy — please consult a veterinarian if you are concerned.")

    lines = []
    lines.append(f"Based on the symptoms you selected for a **{category}**, the system applied clinical rules and found the following possible concerns:\n")

    for m in matched[:4]:  # top results
        matched_names = []
        for sid in m["matched_symptoms"]:
            for s in SYMPTOMS.get(category, []):
                if s["id"] == sid:
                    matched_names.append(s["name"])
                    break
        lines.append(f"- **{m['name']}** (Urgency: {m['urgency']})")
        lines.append(f"  Matched on: {', '.join(matched_names)}")
        lines.append(f"  Confidence indicator: {int(m['score']*100)}%\n")

    return "\n".join(lines)
