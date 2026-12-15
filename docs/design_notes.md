# Design Notes – Knowledge Representation & Reasoning in Vet-CDSS

## Why KRR?

Clinical decision support systems benefit greatly from **explicit knowledge** rather than pure statistical models because:

1. **Explainability** – Veterinarians and pet owners need to understand *why* a recommendation was made.
2. **Safety** – Critical conditions (egg binding, urinary blockage, respiratory distress) must be reliably flagged.
3. **Maintainability** – Domain experts can review and update rules without retraining a model.
4. **Data scarcity** – High-quality labeled veterinary case data is limited compared to human medicine.

## Knowledge Representation Choices

### 1. Categories & Symptoms
- Hierarchical but simple: Category → list of Symptom objects
- Each symptom carries a **weight** reflecting clinical importance (e.g. egg binding = 5, mild diarrhea = 2)

### 2. Conditions
- Each condition is a structured record containing:
  - Applicable categories
  - Key symptoms (the “IF” part of rules)
  - Urgency level
  - Human-readable description and advice
  - Red-flag signs

### 3. Reasoning Strategy
Current version uses a transparent scoring approach that approximates clinical rules:

```
IF category matches
AND one or more key symptoms are present
THEN propose the condition with a confidence score
```

High-weight symptoms (weight ≥ 4) give an extra boost so that emergencies like egg binding or urinary blockage rise to the top even if only one key symptom is selected.

### Future KRR Enhancements
- Full production-rule engine (e.g. experta or durable-rules)
- Ontology in OWL (species, anatomical systems, disease taxonomy)
- Backward chaining for “what additional symptoms would confirm X?”
- Uncertainty handling (certainty factors or simple Bayesian updates)

## Special Focus: Avian Egg Binding

Egg binding is one of the most time-critical conditions in pet birds. The system is deliberately designed so that selecting the “Egg binding / Straining to lay” symptom immediately surfaces an **Emergency** recommendation with clear first-aid guidance (warmth, quiet, do not attempt home removal, go to avian vet).

This demonstrates the value of explicit knowledge representation for high-stakes veterinary scenarios.
