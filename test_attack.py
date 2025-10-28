import requests 
import json 
 
# Test 1: Attack scenario 
print("Testing ATTACK scenario...") 
attack_data = { 
    "values": { 
        "flow_pkts_s": 800.0, 
        "syn_flag_cnt": 150.0, 
        "dst_port": 80.0, 
        "flow_iat_mean": 0.001, 
        "init_bwd_win_byts": 0.0, 
        "flow_byts_s": 50000.0, 
        "totlen_fwd_pkts": 40000.0 
    } 
} 
response = requests.post("http://127.0.0.1:8000/predict", json=attack_data) 
result = response.json() 
print(f"Attack Probability: {result['prob_attack']:.2f}") 
print(f"Prediction: {'ATTACK' if result['label']==1 else 'NORMAL'}") 
 
# Test 2: Normal scenario 
print("\nTesting NORMAL scenario...") 
normal_data = { 
    "values": { 
        "flow_pkts_s": 10.0, 
        "syn_flag_cnt": 1.0, 
        "dst_port": 443.0, 
        "flow_iat_mean": 0.1, 
        "init_bwd_win_byts": 8192.0, 
        "flow_byts_s": 1000.0, 
        "totlen_fwd_pkts": 500.0 
    } 
} 
response = requests.post("http://127.0.0.1:8000/predict", json=normal_data) 
result = response.json() 
print(f"Attack Probability: {result['prob_attack']:.2f}") 
print(f"Prediction: {'ATTACK' if result['label']==1 else 'NORMAL'}") 
