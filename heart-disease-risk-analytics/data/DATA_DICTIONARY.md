# UCI Heart Disease – Data Dictionary

| Feature | Description | Type | Range |
|---|---|---|---|
| age | Age in years | numeric | 29-77 |
| sex | Sex (1=Male, 0=Female) | binary | 0/1 |
| cp | Chest Pain Type: 0=Typical angina, 1=Atypical angina, 2=Non-anginal, 3=Asymptomatic | categorical | 0-3 |
| trestbps | Resting blood pressure (mm Hg) | numeric | 94-200 |
| chol | Serum cholesterol (mg/dl) | numeric | 126-564 |
| fbs | Fasting blood sugar >120 mg/dl (1=true, 0=false) | binary | 0/1 |
| restecg | Resting ECG: 0=normal,1=ST-T abnormality,2=LV hypertrophy | categorical | 0-2 |
| thalach | Maximum heart rate achieved | numeric | 71-202 |
| exang | Exercise induced angina (1=yes, 0=no) | binary | 0/1 |
| oldpeak | ST depression induced by exercise | numeric | 0-6.2 |
| slope | Slope peak exercise ST: 0=upsloping,1=flat,2=downsloping | categorical | 0-2 |
| ca | Number of major vessels (0-3) colored by fluoroscopy | numeric | 0-4 |
| thal | Thalassemia: 1=normal,2=fixed defect,3=reversible defect | categorical | 0-3 |
| target | Heart disease (1=Disease, 0=No Disease) – **clinical-harmonized** | binary | 0/1 |

Source file originally encodes target inverted (1=healthy). Pipeline: `target = 1 - target`.

n=303, Cleveland Clinic Foundation, Detrano et al.
