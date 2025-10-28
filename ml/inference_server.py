# ml/inference_server.py
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Dict

# Initialize the FastAPI app
app = FastAPI(title="DDoS Prediction API", version="1.0")

# --- Loading the Model ---
MODEL_PATH = 'rf_syn.pkl'
print(f"Loading model from: {MODEL_PATH}")
try:
    model_pack = joblib.load(MODEL_PATH)
    model = model_pack['model']
    model_features = model_pack['features']
    print("Model and features loaded successfully.")
except FileNotFoundError:
    print(f"Error: Model file not found at {MODEL_PATH}")
    model = None
    model_features = []

# --- Defining the Input Data Structure ---
class PredictionRequest(BaseModel):
    values: Dict[str, float] = Field(..., example={
        "flow_pkts_s": 500.0,
        "syn_flag_cnt": 50.0,
        "ack_flag_cnt": 1.0,
        "flow_iat_mean": 0.002
    })

# --- Defining the Output Data Structure ---
class PredictionResponse(BaseModel):
    prob_attack: float
    label: int

# --- API Endpoint Definition ---
@app.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest):
    if not model:
        return {"error": "Model is not loaded."}
    
    feature_vector = [payload.values.get(f, 0.0) for f in model_features]
    prediction_array = [feature_vector]
    prob = model.predict_proba(prediction_array)[0, 1]
    label = 1 if prob > 0.5 else 0
    
    return {"prob_attack": prob, "label": label}

@app.get("/")
def read_root():
    return {"message": "DDoS Prediction API is running. Go to /docs for more info."} 
# Start the server 
if __name__ == "__main__": 
    import uvicorn 
    uvicorn.run(app, host="127.0.0.1", port=8000) 
