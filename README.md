# GreenOps AI

**An Intelligent Digital Twin and Decision-Support Platform for Plastic Waste-to-Energy Systems**

GreenOps AI is an academic AI/data-driven prototype aligned with **UN SDG 13: Climate Action**. It transforms the GreenOps plastic-waste-to-syngas concept into an interactive software demonstrator.

## Features
- Executive KPI dashboard
- AI-inspired transparent process-performance surrogate model
- GreenOps Intelligence Score
- Explainable optimization recommendations
- Simplified digital-twin process view
- Scenario A/B comparison
- Climate-impact indicator

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Run the Streamlit demo
```bash
streamlit run app.py
```

### Run the Flask website
```bash
python webapp.py
```

## Academic integrity and limitations
The current model is a **prototype trained/calibrated through synthetic, engineering-inspired assumptions**, not a validated industrial gasification model. Outputs must not be used for plant control, safety decisions, emissions compliance, or investment decisions. A future version should use validated pilot-plant or peer-reviewed experimental datasets.

## SDG
**SDG 13 — Climate Action:** exploring data-driven optimization of lower-carbon waste-to-energy pathways.
