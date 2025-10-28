# ml/train_model.py
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score

print("Loading processed data...")
# CORRECTED: The path now correctly points from the root directory.
df = pd.read_csv('data/SDN_TCP_SYN/processed_features.csv')

# Safely select features by excluding known non-feature columns
EXCLUDE_COLS = ['flow_id', 'src_ip', 'dst_ip', 'timestamp', 'label', 'label_bin']
FEATURES = [
    c for c in df.columns 
    if c not in EXCLUDE_COLS and pd.api.types.is_numeric_dtype(df[c])
]

print(f"Using {len(FEATURES)} features for training: {FEATURES}")

X = df[FEATURES].values
y = df['label_bin'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.2, random_state=42)

print("Training RandomForestClassifier...")
# Using class_weight='balanced' is good practice for imbalanced datasets
clf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1, class_weight='balanced')
clf.fit(X_train, y_train)
print("Training complete.")

print("\n--- Model Evaluation ---")
y_pred = clf.predict(X_test)
print(classification_report(y_test, y_pred))
print("ROC AUC Score:", roc_auc_score(y_test, clf.predict_proba(X_test)[:,1]))
print("----------------------\n")

# Save model and the exact feature list (in order)
# CORRECTED: The save path also needs to be relative to the root directory.
model_path = 'ml/rf_syn.pkl'
joblib.dump({'model': clf, 'features': FEATURES}, model_path)
print(f"✅ Model and feature list saved to: {model_path}")