# Veterinary Clinical Decision Support System (Vet-CDSS)

A **Knowledge Representation & Reasoning (KRR)** based clinical decision support system for pet owners and veterinary students.

## Project Concept
Pet owner / user selects:
1. Pet Category (Dog, Cat, Bird, Rabbit, Guinea Pig, Hamster)
2. Symptoms (multi-select)
3. System returns possible conditions, urgency and advice

## Key Features
- Species-specific knowledge base
- Explicit IF-THEN clinical rules (classic KRR)
- Explainable recommendations
- Focus on high-risk conditions (egg binding, GI stasis, wet tail, bloat, urinary blockage, etc.)
- Easy to extend with new symptoms, conditions, and rules

## Current Coverage (Expanded Version)

| Category     | Symptoms | Example Critical Conditions          |
|--------------|----------|--------------------------------------|
| Dog          | 15       | Bloat, Seizure, Respiratory distress |
| Cat          | 15       | Urinary blockage, Anorexia           |
| Bird         | 14       | Egg binding, Respiratory problems    |
| Rabbit       | 12       | GI Stasis, Dental disease            |
| Guinea Pig   | 12       | Anorexia, Respiratory, Scurvy        |
| Hamster      | 12       | Wet Tail, Respiratory infection      |

**Total: 6 categories • ~80 symptoms • 36 conditions**

## Tech Stack
- Python 3.10+
- Streamlit (web UI)
- Pure Python rule engine

## How to Run

```bash
cd vet-cdss
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure
```
vet-cdss/
├── app.py
├── requirements.txt
├── knowledge/
│   └── knowledge_base.py       # Expanded knowledge base
├── rules/
│   └── reasoning_engine.py
├── ui/
│   ├── styles.py
│   └── components.py
├── data/
│   └── sample_cases.json
└── docs/
    └── design_notes.md
```

## Future Improvements
- More species (Reptiles, Ferrets)
- Free-text symptom input
- Ontology support (OWL)
- Case history saving

---
Created as a respectful implementation of Knowledge Representation & Reasoning principles applied to veterinary medicine.
