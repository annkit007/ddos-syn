# ml/preprocess.py
import pandas as pd
import numpy as np
import sys
import os

def clean_col_names(df):
    """
    Cleans column names by stripping leading/trailing whitespace,
    replacing spaces and special characters with underscores, and making them lowercase.
    """
    cols = df.columns
    new_cols = []
    for col in cols:
        new_col = col.strip().lower().replace(' ', '_').replace('-', '_').replace('/', '_')
        new_cols.append(new_col)
    df.columns = new_cols
    return df

def load_sdn_csv(path):
    """Loads the dataset and handles potential FileNotFoundError."""
    if not os.path.exists(path):
        print(f"Error: The file was not found at the specified path: {path}")
        print("Please make sure the 'TCPSYNCDATASET.csv' file is in the 'data/SDN_TCP_SYN/' directory.")
        sys.exit(1) # Exit the script if the file doesn't exist
        
    print(f"Loading dataset from: {path}")
    df = pd.read_csv(path)
    print("Dataset loaded successfully.")
    return df

def basic_eda(df):
    """Performs and prints a basic exploratory data analysis."""
    print("\n--- Basic EDA ---")
    print(f"Dataset shape: {df.shape}")
    print("\nLabels distribution:\n", df['label'].value_counts())
    print("\nNull values per column (Top 10):\n", df.isnull().sum().sort_values(ascending=False).head(10))
    # Describe some key features if they exist
    key_features = ['syn_flag_cnt', 'ack_flag_cnt', 'flow_pkts_s', 'flow_duration']
    existing_key_features = [f for f in key_features if f in df.columns]
    if existing_key_features:
        print("\nDescription of key features:")
        print(df[existing_key_features].describe())
    print("-----------------\n")

def feature_engineer(df):
    """Engineers features and creates the binary label."""
    print("Starting feature engineering...")
    
    # Clean column names first
    df = clean_col_names(df)
    print("Cleaned column names:", list(df.columns))

    # --- Feature Selection ---
    # Define potential feature names (in cleaned format)
    feature_candidates = [
        'flow_pkts_s', 'flow_iat_mean', 'flow_iat_std', 'fwd_iat_mean', 'bwd_iat_mean',
        'syn_flag_cnt', 'ack_flag_cnt', 'fin_flag_cnt', 'rst_flag_cnt',
        'pkt_len_mean', 'pkt_len_std', 'pkt_len_max', 'tot_fwd_pkts', 'tot_bwd_pkts',
        'flow_duration'
    ]
    
    # Select only the columns that actually exist in the dataframe
    feature_cols = [col for col in feature_candidates if col in df.columns]
    print(f"\nFound {len(feature_cols)} matching feature columns to use: {feature_cols}")

    # Handle infinity values that can result from division by zero
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    
    # Fill any missing values in feature columns with 0
    df[feature_cols] = df[feature_cols].fillna(0)
    print("Filled NaN and infinity values in feature columns.")

    # --- Label Creation ---
    # Create the binary label: 1 for attack, 0 for benign/normal
    if 'label' in df.columns:
        df['label_bin'] = df['label'].apply(
            lambda x: 1 if 'ddos' in str(x).lower() or 'attack' in str(x).lower() else 0
        )
        print("\nCreated binary label 'label_bin'.")
        print("New label distribution:\n", df['label_bin'].value_counts())
    else:
        print("Error: 'label' column not found after cleaning. Cannot create binary label.")
        sys.exit(1)
        
    return df, feature_cols

if __name__ == "__main__":
    csv_path = 'data/SDN_TCP_SYN/TCPSYNCDATASET.csv'
    
    df_raw = load_sdn_csv(csv_path)
    
    df_processed, selected_features = feature_engineer(df_raw)
    
    basic_eda(df_processed)
    
    output_path = 'data/SDN_TCP_SYN/processed_features.csv'
    df_processed.to_csv(output_path, index=False)
    print(f"\n✅ Successfully saved processed data to: {output_path}")