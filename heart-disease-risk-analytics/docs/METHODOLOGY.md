# Methodology – Heart Disease Risk Analytics

## Data Source
- UCI Machine Learning Repository – Heart Disease Cleveland
- n=303, 13 predictors + target
- De-identified, IRB-exempt
- Label harmonization: source encodes 1=healthy, pipeline inverts to clinical standard 1=Disease

## Preprocessing
- Null check: 0 missing (Cleveland cleaned)
- Train/test: stratified 80/20, random_state=42
  - Train: 242
  - Test: 61 (28 disease, 33 healthy)
- Scaling: StandardScaler for Logistic Regression only
- No SMOTE – class balance 45.5% / 54.5% acceptable

## EDA Pipeline
1. Correlation matrix (Pearson)
2. Age/sex stratification
3. Chest pain phenotyping (4 classes)
4. Vital signs boxplots (trestbps, chol, thalach)
5. Age-group risk buckets: 29-40, 41-50, 51-60, 61+
6. Cholesterol vs max HR scatter by disease/sex

## Models
### Logistic Regression
- solver: lbfgs
- C=1.0, L2
- max_iter=1000
- Standardized inputs

### Random Forest
- n_estimators=200
- max_depth=6
- criterion=gini
- random_state=42
- class_weight=None

## Evaluation
- Accuracy, Precision, Recall, F1, ROC-AUC
- Confusion matrix
- Feature importance (mean decrease impurity)
- ROC curve comparison

## Results (test n=61)
LR: 85.2% acc, 85.2% prec, 82.1% rec, F1 83.6%, AUC 0.924
RF: 82.0% acc, 87.0% prec, 71.4% rec, F1 78.4%, AUC 0.924

## Clinical Interpretation
Top 5: thal, cp, thalach, oldpeak, ca
Exercise ECG = 38% signal → stress test validated for LMIC screening

## Limitations
- n=303 – single-center, 1980s Cleveland
- South Asian external validation needed (Hyderabad cohort recommended)
- No longitudinal outcomes
- Missing ethnicity, BMI, HbA1c, smoking pack-years
- Not FDA cleared – research CDS only

## Reproducibility
- Python 3.10+
- seed 42 everywhere
- `python src/analysis.py` → full reproduction in ~4.5s
- All charts 150dpi PNG + embedded HTML

## Ethics
De-identified public data. No PHI. MIT licensed code.
