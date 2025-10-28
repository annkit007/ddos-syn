import joblib 
model_pack = joblib.load('ml/rf_syn.pkl') 
features = model_pack['features'] 
print('Total features:', len(features)) 
print('\nAll 79 features:') 
for i, f in enumerate(features, 1): 
    print(f'{i}. {f}') 
