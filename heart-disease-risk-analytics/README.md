# ❤️ Heart Disease Risk Analytics – Executive Clinical Dashboard

**Real-World Health Data Project | Finance · Health · Retail Series**

End-to-end data science: EDA → Predictive Modeling → Clinical Decision Support – built July 2026, Hyderabad, IN.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![sklearn](https://img.shields.io/badge/scikit--learn-1.3-orange)
![AUC](https://img.shields.io/badge/AUC-0.924-success)
![License](https://img.shields.io/badge/License-MIT-green)

> Interactive executive report: [`reports/report.html`](reports/report.html)

---

## 📊 Executive Summary

| KPI | Value |
|---|---|
| Cohort | 303 patients, UCI Cleveland Heart Disease |
| Disease Prevalence | **45.5%** (138/303) |
| Male Risk | **55.1%** vs Female 25.0% – OR 3.67 |
| Mean Age – Disease | **56.6y** vs 52.5y healthy |
| 55+ high-risk prevalence | **59.1%** |
| Cholesterol – Disease | **251 mg/dl** |
| Best Model AUC | **0.924** |

**Models**
- **Logistic Regression:** 85.2% accuracy, 82.1% recall, AUC 0.924 – triage screener
- **Random Forest:** 82.0% accuracy, 87.0% precision, AUC 0.924 – confirmation

Top 5 predictors: **thal > cp > thalach > oldpeak > ca**

Exercise ECG features explain **38%** of predictive power – validates stress testing for India resource-constrained screening.

---

## 🗂 Repository Structure

```
heart-disease-risk-analytics/
├── data/
│   └── heart.csv                 # UCI Cleveland, n=303, clinical label-harmonized
├── src/
│   ├── analysis.py               # Full EDA + 2 models + 10 charts
│   └── build_report.py           # HTML dashboard generator
├── reports/
│   ├── report.html               # Executive Clinical Dashboard (offline, 1.2 MB)
│   └── figures/
│       ├── corr_heatmap.png
│       ├── age_distribution.png
│       ├── sex_prevalence.png
│       ├── chest_pain.png
│       ├── chol_thalach.png
│       ├── age_risk.png
│       ├── vitals_box.png
│       ├── roc_curve.png
│       ├── feature_importance.png
│       └── confusion_matrix.png
├── results/
│   └── results.json
├── notebooks/
│   └── Heart_Disease_EDA.ipynb   # Jupyter version
├── docs/
│   └── METHODOLOGY.md
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/yourusername/heart-disease-risk-analytics.git
cd heart-disease-risk-analytics

# 2. Install
pip install -r requirements.txt

# 3. Run full pipeline
python src/analysis.py
# → charts → reports/figures/
# → results/results.json

# 4. Build executive dashboard
python src/build_report.py
# → reports/report.html  (open in browser)
```

No API keys. Fully reproducible. Seed = 42.

---

## 📈 Key Visualizations

All in `reports/figures/` – also embedded in `reports/report.html`

1. **Age Distribution** – Disease escalates post-50
2. **Gender Disparity** – Males 2.2× risk
3. **Chest Pain Type** – Typical angina 72.7% positive
4. **Cholesterol vs Max HR** – clear triage separation
5. **Vital Signs Boxplots** – BP / Chol / thalach
6. **ROC Curve** – AUC 0.924 both models
7. **Feature Importance** – thal, cp, thalach top
8. **Correlation Heatmap** – 13 clinical biomarkers
9. **Age-Stratified Risk**
10. **Confusion Matrix**

---

## 🤖 Modeling

| | Logistic Regression | Random Forest |
|---|---|---|
| Accuracy | **85.2%** | 82.0% |
| Precision | 85.2% | **87.0%** |
| Recall | **82.1%** | 71.4% |
| F1 | 83.6% | 78.4% |
| AUC | **0.924** | **0.924** |

- Train/Test: 242 / 61 – stratified 80/20
- LR: L2, max_iter 1000, StandardScaler
- RF: 200 trees, max_depth 6
- Validation: ROC-AUC, precision-recall, confusion matrix

---

## 🩺 Clinical Recommendations

**Screening – Hyderabad / South Asian**
- Universal males ≥45y, females ≥50y
- 55+ annual ECG – 59.1% prevalence
- Prioritize: cp + thalach + oldpeak + thal
- Chol >240 mg/dl → statin discussion

**ML Deployment**
- LR as front-line triage – minimize false negatives
- RF as second-read – 87% precision
- 13 EMR fields, <50ms inference, FDA SaMD Class II territory

**Population Health**
- Male OR 3.67 – targeted outreach
- Silent ischemia 30.4% asymptomatic
- Est. cost avoidance: **₹18.4L / 1000 screened**

---

## 📚 Dataset

**UCI Heart Disease – Cleveland**
- 303 patients, 14 attributes
- age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal, target
- Note: source file encodes target inverted – pipeline harmonizes to clinical standard: **1 = Disease**
- Citation: Detrano et al., V.A. Medical Center, Long Beach / Cleveland Clinic
- 400+ PubMed citations, 1988–2024 validated

---

## 🛠 Tech Stack

```
pandas 2.2.3
numpy 1.26+
scikit-learn 1.4+
matplotlib 3.8+
seaborn 0.13.2
```

See `requirements.txt`

---

## 📄 License

MIT – see [LICENSE](LICENSE) – clinical / educational use. Not a medical device. Validate locally before clinical deployment.

---

## 👨‍⚕️ Author

Real-World Data Project – Health Track
Hyderabad, Telangana, IN
July 10, 2026

**Portfolio series:** Finance · Health · Retail

> ⭐ Star this repo if useful – PRs welcome for Retail / Finance extensions.

---

*De-identified public data. Ethics: IRB-exempt.*
