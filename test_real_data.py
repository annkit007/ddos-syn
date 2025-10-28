import requests 
 
# Real DDOS sample from your dataset 
print("Testing with REAL DDOS data...") 
ddos_data = { 
    "values": { 
        "flow_pkts_s": 0.199631148, 
        "syn_flag_cnt": 0.0, 
        "dst_port": 0.0, 
        "flow_iat_mean": 7513857.5, 
        "init_bwd_win_byts": -1.0, 
        "flow_byts_s": 0.0, 
        "totlen_fwd_pkts": 0.0 
    } 
} 
response = requests.post("http://127.0.0.1:8000/predict", json=ddos_data) 
result = response.json() 
print(f"Attack Probability: {result['prob_attack']:.4f}") 
print(f"Prediction: {'DDOS ATTACK' if result['label']==1 else 'NORMAL'}") 
 
# Real Normal sample from your dataset 
print("\nTesting with REAL NORMAL data...") 
normal_data = { 
    "values": { 
        "flow_pkts_s": 222222.2222, 
        "syn_flag_cnt": 0.0, 
        "dst_port": 48066.0, 
        "flow_iat_mean": 9.0, 
        "init_bwd_win_byts": 419.0, 
        "flow_byts_s": 3444444.444, 
        "totlen_fwd_pkts": 0.0 
    } 
} 
response = requests.post("http://127.0.0.1:8000/predict", json=normal_data) 
result = response.json() 
print(f"Attack Probability: {result['prob_attack']:.4f}") 
print(f"Prediction: {'DDOS ATTACK' if result['label']==1 else 'NORMAL'}") 
