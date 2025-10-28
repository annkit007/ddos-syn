# eval_model.py
import joblib, pandas as pd, numpy as np
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
import math

pkl = 'ml/rf_syn.pkl'
csv = 'data/SDN_TCP_SYN/processed_features.csv'

print("Loading model from:", pkl)
pkg = joblib.load(pkl)
model = pkg['model']
features = pkg['features']
print("Number of features in model:", len(features))

print("\nLoading CSV from:", csv)
df = pd.read_csv(csv)
print("CSV shape:", df.shape)

# ensure we only use rows without NaNs in feature set + label
required = features + ['label_bin']
print("Checking NaNs in required columns...")
nan_counts = df[required].isnull().sum()
print(nan_counts[nan_counts>0] if nan_counts.any() else "No NaNs in required columns")

df_eval = df.dropna(subset=required)
print("Rows available for evaluation after dropping NaNs:", df_eval.shape[0])

X = df_eval[features].astype(float).values
y = df_eval['label_bin'].astype(int).values

print("\nRunning predictions...")
y_pred = model.predict(X)
if hasattr(model, "predict_proba"):
    y_prob = model.predict_proba(X)[:,1]
else:
    y_prob = None

print("\nClassification report:")
print(classification_report(y, y_pred, digits=4))

if y_prob is not None:
    try:
        auc = roc_auc_score(y, y_prob)
        print("ROC AUC:", round(auc,4))
    except Exception as e:
        print("ROC AUC error:", e)

print("\nConfusion matrix (rows=true, cols=pred):")
print(confusion_matrix(y, y_pred))

# Feature importances if available (RandomForest)
if hasattr(model, "feature_importances_"):
    importances = model.feature_importances_
    feat_imp = sorted(zip(features, importances), key=lambda x: x[1], reverse=True)
    print("\nTop 15 feature importances:")
    for f, imp in feat_imp[:15]:
        print(f"{f:30s} {imp:.6f}")
else:
    print("\nModel has no feature_importances_ attribute.")
