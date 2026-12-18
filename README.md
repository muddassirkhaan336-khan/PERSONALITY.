# 🧠 Insight360 – Big Five Personality Analyzer

Streamlit app built on the **IPIP Big Five dataset** (1,015,341 respondents; 597,204 clean answers used), with machine learning,
population comparison, career matching and growth missions.

## Features
- **80 questions in 8 categories** – the 50 official Big Five statements (Extraversion, Emotions, Agreeableness, Conscientiousness, Openness) plus Leadership, Work Style and Growth. New glass sliders from 0 to 100, **5 questions on the left and 5 on the right**.
- **AI archetype** (6 types found by K-Means clustering on 597k people) with a confidence score
- **Country comparison** – compare yourself with the whole world or one of 48 countries; the app shows the country name and how many people there share your archetype
- **New result graphs** – bullet confidence bar, dumbbell chart (you vs typical person), bell curves of the population, sunburst of 10 qualities, lollipop strength meter
- **Top 3 careers** picked from 62, **3 power-up missions**, downloadable report (.txt) and scores (.csv)
- ⚡ **Quick Insight (ML)** – answer 10 questions and a Gradient Boosting model predicts all 5 scores (R² = 0.71 on unseen data; 4 models compared)
- 🎲 Fill demo answers · 🔄 New person / Reset · animations (progress sequence, pop-in tiles, growing bars, balloons)

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Re-train the models (optional)
Download `data-final.csv` (Big Five dataset) and run:
```bash
python train_model.py data-final.csv
```
It rewrites `insight360_model.json` (norms, country stats, archetypes, quick-model coefficients), `insight360_quick.joblib` and `model_comparison.csv`.

## Deploy free on Streamlit Community Cloud
1. Push this folder to GitHub (keep `.streamlit/config.toml`, the `.json` and the `.joblib` in the root).
2. https://share.streamlit.io → **New app** → repo, branch `main`, main file `app.py` → **Deploy**.

> For self-reflection and learning only – not a clinical, hiring or diagnostic tool.
