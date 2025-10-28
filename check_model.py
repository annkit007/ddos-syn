import joblib, pandas as pd

pkl = 'ml/rf_syn.pkl'
csv = 'data/SDN_TCP_SYN/processed_features.csv'

print("Using model file:", pkl)
print("Using dataset file:", csv)

pkg = joblib.load(pkl)
print("Keys found in model package:", list(pkg.keys()))

features = pkg.get('features', [])
print(f"\nModel expects {len(features)} features")
print("First 40 features:", features[:40])

df = pd.read_csv(csv)
print("\nCSV shape:", df.shape)

missing = [f for f in features if f not in df.columns]
print("\nMissing features count:", len(missing))
if missing:
    print("Examples of missing features:", missing[:50])
else:
    print("✅ All model features exist in the dataset.")
