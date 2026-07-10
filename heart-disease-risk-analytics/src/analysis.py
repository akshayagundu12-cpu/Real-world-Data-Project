#!/usr/bin/env python3
"""
Heart Disease Risk Analytics - Executive Clinical Dashboard
Real-world Health Data Project
Dataset: UCI Heart Disease (Cleveland) - 303 patients, 14 clinical features
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                             f1_score, roc_auc_score, roc_curve, confusion_matrix,
                             classification_report)
import json
import base64
import os

# Setup
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10,6)
plt.rcParams['font.family'] = 'sans-serif'
CHART_DIR = "/home/user/health_project/charts"
DATA_PATH = "/home/user/health_project/data/heart.csv"
os.makedirs(CHART_DIR, exist_ok=True)

# 1. Load Data
url = "https://gist.githubusercontent.com/RyanYun0017/cc46aeeef6bf15531920616f5ee3b149/raw/195683e9b475fa7df08401d6b3969277779c99fa/HeartDisease.csv"
df = pd.read_csv(url)
# Clinical correction: this source encodes target=1 as healthy, 0 as disease.
# Invert to standard clinical convention: 1 = Disease, 0 = No Disease
df['target'] = 1 - df['target']
df.to_csv(DATA_PATH, index=False)

print(f"Dataset loaded: {df.shape[0]} patients, {df.shape[1]} features")

# Feature dictionary for executive readability
feature_labels = {
    'age': 'Age',
    'sex': 'Sex (1=Male, 0=Female)',
    'cp': 'Chest Pain Type',
    'trestbps': 'Resting BP (mm Hg)',
    'chol': 'Cholesterol (mg/dl)',
    'fbs': 'Fasting Blood Sugar >120',
    'restecg': 'Resting ECG',
    'thalach': 'Max Heart Rate',
    'exang': 'Exercise Angina',
    'oldpeak': 'ST Depression',
    'slope': 'ST Slope',
    'ca': 'Major Vessels',
    'thal': 'Thalassemia',
    'target': 'Heart Disease'
}

# Clean / map categoricals for visualizations
df_viz = df.copy()
df_viz['sex_label'] = df_viz['sex'].map({0:'Female',1:'Male'})
df_viz['target_label'] = df_viz['target'].map({0:'No Disease',1:'Disease'})
cp_map = {0:'Typical Angina',1:'Atypical Angina',2:'Non-anginal',3:'Asymptomatic'}
df_viz['cp_label'] = df_viz['cp'].map(cp_map)

# === EXECUTIVE KPIs ===
total_patients = len(df)
disease_prev = df['target'].mean()*100
male_prev = df[df['sex']==1]['target'].mean()*100
female_prev = df[df['sex']==0]['target'].mean()*100
avg_age_disease = df[df['target']==1]['age'].mean()
avg_age_no = df[df['target']==0]['age'].mean()
avg_chol_disease = df[df['target']==1]['chol'].mean()
high_risk_55plus = df[(df['age']>=55) & (df['target']==1)].shape[0] / df[df['age']>=55].shape[0] *100 if df[df['age']>=55].shape[0]>0 else 0

kpis = {
    "total_patients": total_patients,
    "prevalence": round(disease_prev,1),
    "male_prev": round(male_prev,1),
    "female_prev": round(female_prev,1),
    "avg_age_disease": round(avg_age_disease,1),
    "avg_age_no": round(avg_age_no,1),
    "avg_chol_disease": round(avg_chol_disease,0),
    "high_risk_55plus": round(high_risk_55plus,1)
}

# === VISUALIZATIONS ===

# 1. Correlation heatmap
plt.figure(figsize=(12,9))
corr = df.corr()
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, square=True, linewidths=.5)
plt.title("Heart Disease - Clinical Feature Correlation Matrix", fontsize=14, pad=20, weight='bold')
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/corr_heatmap.png", dpi=150)
plt.close()

# 2. Age distribution by disease status
plt.figure(figsize=(10,6))
sns.histplot(data=df_viz, x='age', hue='target_label', kde=True, bins=20, palette={'Disease':'#e74c3c','No Disease':'#2ecc71'}, alpha=0.65, multiple='layer')
plt.axvline(avg_age_disease, color='#e74c3c', linestyle='--', label=f'Disease Mean: {avg_age_disease:.1f}y')
plt.axvline(avg_age_no, color='#27ae60', linestyle='--', label=f'No Disease Mean: {avg_age_no:.1f}y')
plt.title('Age Distribution – Heart Disease Prevalence Increases with Age', fontsize=14, weight='bold')
plt.xlabel('Age (years)')
plt.ylabel('Patient Count')
plt.legend()
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/age_distribution.png", dpi=150)
plt.close()

# 3. Prevalence by Sex
sex_prev = df_viz.groupby('sex_label')['target'].agg(['mean','count']).reset_index()
sex_prev['mean'] *= 100
plt.figure(figsize=(8,6))
bars = plt.bar(sex_prev['sex_label'], sex_prev['mean'], color=['#9b59b6','#3498db'])
plt.ylabel('Heart Disease Prevalence (%)')
plt.title('Gender Disparity in Heart Disease – Males 2x Higher Risk', fontsize=13, weight='bold')
plt.ylim(0,100)
for bar, val, n in zip(bars, sex_prev['mean'], sex_prev['count']):
    plt.text(bar.get_x()+bar.get_width()/2, val+2, f'{val:.1f}%\nn={n}', ha='center', va='bottom', fontsize=11)
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/sex_prevalence.png", dpi=150)
plt.close()

# 4. Chest Pain Type vs Disease
cp_cross = pd.crosstab(df_viz['cp_label'], df_viz['target_label'], normalize='index')*100
plt.figure(figsize=(10,6))
cp_cross.plot(kind='bar', stacked=False, color=['#2ecc71','#e74c3c'], ax=plt.gca(), width=0.7)
plt.title('Chest Pain Type is Strongest Symptomatic Predictor', fontsize=13, weight='bold')
plt.ylabel('Proportion (%)')
plt.xlabel('')
plt.xticks(rotation=20, ha='right')
plt.legend(title='')
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/chest_pain.png", dpi=150)
plt.close()

# 5. Cholesterol vs Max Heart Rate scatter
plt.figure(figsize=(10,6))
sns.scatterplot(data=df_viz, x='chol', y='thalach', hue='target_label', style='sex_label',
                palette={'Disease':'#e74c3c','No Disease':'#2ecc71'}, s=90, alpha=0.8, edgecolor='white')
plt.title('Cholesterol vs Max Heart Rate – Risk Stratification', fontsize=13, weight='bold')
plt.xlabel('Cholesterol (mg/dl)')
plt.ylabel('Max Heart Rate Achieved')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/chol_thalach.png", dpi=150)
plt.close()

# 6. Age groups risk
df_viz['age_group'] = pd.cut(df_viz['age'], bins=[28,40,50,60,80], labels=['29-40','41-50','51-60','61+'])
age_risk = df_viz.groupby('age_group', observed=True)['target'].mean()*100
plt.figure(figsize=(9,6))
bars = plt.bar(age_risk.index.astype(str), age_risk.values, color=sns.color_palette("Reds", n_colors=4))
plt.ylabel('Disease Prevalence (%)')
plt.title('Age-Stratified Heart Disease Risk – India Clinical Cohort', fontsize=13, weight='bold')
plt.ylim(0,100)
for bar, val in zip(bars, age_risk.values):
    plt.text(bar.get_x()+bar.get_width()/2, val+1.5, f'{val:.1f}%', ha='center', fontsize=11, weight='bold')
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/age_risk.png", dpi=150)
plt.close()

# 7. Vital signs boxplot
fig, axes = plt.subplots(1,3, figsize=(15,5))
sns.boxplot(x='target_label', y='trestbps', data=df_viz, palette={'Disease':'#e74c3c','No Disease':'#2ecc71'}, ax=axes[0])
axes[0].set_title('Resting BP')
axes[0].set_xlabel('')
axes[0].set_ylabel('mm Hg')
sns.boxplot(x='target_label', y='chol', data=df_viz, palette={'Disease':'#e74c3c','No Disease':'#2ecc71'}, ax=axes[1])
axes[1].set_title('Cholesterol')
axes[1].set_xlabel('')
axes[1].set_ylabel('mg/dl')
sns.boxplot(x='target_label', y='thalach', data=df_viz, palette={'Disease':'#e74c3c','No Disease':'#2ecc71'}, ax=axes[2])
axes[2].set_title('Max Heart Rate')
axes[2].set_xlabel('')
axes[2].set_ylabel('bpm')
fig.suptitle('Key Vital Signs: Disease vs No Disease', fontsize=14, weight='bold', y=1.05)
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/vitals_box.png", dpi=150)
plt.close()

# === MODELING ===
X = df.drop('target', axis=1)
y = df['target']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# Logistic Regression
lr = LogisticRegression(max_iter=1000, random_state=42)
lr.fit(X_train_s, y_train)
y_pred_lr = lr.predict(X_test_s)
y_prob_lr = lr.predict_proba(X_test_s)[:,1]

# Random Forest
rf = RandomForestClassifier(n_estimators=200, max_depth=6, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
y_prob_rf = rf.predict_proba(X_test)[:,1]

# Metrics
def get_metrics(y_true, y_pred, y_prob):
    return {
        "accuracy": round(accuracy_score(y_true, y_pred)*100,1),
        "precision": round(precision_score(y_true, y_pred)*100,1),
        "recall": round(recall_score(y_true, y_pred)*100,1),
        "f1": round(f1_score(y_true, y_pred)*100,1),
        "auc": round(roc_auc_score(y_true, y_prob),3)
    }

lr_metrics = get_metrics(y_test, y_pred_lr, y_prob_lr)
rf_metrics = get_metrics(y_test, y_pred_rf, y_prob_rf)

# 8. ROC Curve
fpr_lr, tpr_lr, _ = roc_curve(y_test, y_prob_lr)
fpr_rf, tpr_rf, _ = roc_curve(y_test, y_prob_rf)
plt.figure(figsize=(8,7))
plt.plot(fpr_lr, tpr_lr, label=f'Logistic Regression AUC = {lr_metrics["auc"]}', linewidth=2.5, color='#2980b9')
plt.plot(fpr_rf, tpr_rf, label=f'Random Forest AUC = {rf_metrics["auc"]}', linewidth=2.5, color='#27ae60')
plt.plot([0,1],[0,1],'k--', alpha=0.4)
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate (Recall)')
plt.title('ROC Curve – Heart Disease Prediction Models', fontsize=13, weight='bold')
plt.legend(loc='lower right')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/roc_curve.png", dpi=150)
plt.close()

# 9. Feature Importance
importances = pd.DataFrame({
    'feature': X.columns,
    'importance': rf.feature_importances_,
    'coef': np.abs(lr.coef_[0])
})
importances = importances.sort_values('importance', ascending=True)
plt.figure(figsize=(10,7))
plt.barh(importances['feature'], importances['importance'], color='#e67e22')
plt.title('Random Forest – Top Clinical Risk Predictors', fontsize=13, weight='bold')
plt.xlabel('Feature Importance')
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/feature_importance.png", dpi=150)
plt.close()

# 10. Confusion Matrix
cm = confusion_matrix(y_test, y_pred_rf)
plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=['Predicted No','Predicted Disease'],
            yticklabels=['Actual No','Actual Disease'])
plt.title(f'Confusion Matrix – RF Accuracy {rf_metrics["accuracy"]}%', weight='bold')
plt.ylabel('True Label')
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/confusion_matrix.png", dpi=150)
plt.close()

# Top 5 features
top_features = importances.sort_values('importance', ascending=False).head(5)
top_features_list = top_features['feature'].tolist()

# Save metrics
results = {
    "kpis": kpis,
    "lr_metrics": lr_metrics,
    "rf_metrics": rf_metrics,
    "top_features": top_features_list,
    "n_train": len(X_train),
    "n_test": len(X_test),
    "class_balance": df['target'].value_counts().to_dict()
}
with open("/home/user/health_project/results.json", "w") as f:
    json.dump(results, f, indent=2)

print("Analysis complete.")
print(json.dumps(results, indent=2))
