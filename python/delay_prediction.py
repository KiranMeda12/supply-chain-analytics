import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

def predict_delays():
    print("Starting Delivery Delay Prediction Model Training...")
    
    # 1. Load Data
    try:
        orders = pd.read_csv('../data/processed/orders_clean.csv')
        inventory = pd.read_csv('../data/processed/inventory_clean.csv')
    except FileNotFoundError:
        print("Processed data not found. Please run data_cleaning.py first.")
        return

    # 2. Feature Engineering
    # Merge orders with inventory to get supplier_id and category
    df = pd.merge(orders, inventory, on=['product_id', 'warehouse_id'], how='left')
    
    # Drop rows where actual delivery date is null (Cancelled/In Transit) for training
    df = df.dropna(subset=['actual_delivery_date'])
    
    # Features to use: quantity, unit_price, warehouse (encoded), category (encoded), supplier (encoded)
    features = ['quantity', 'unit_price_x', 'warehouse_id', 'category', 'supplier_id']
    target = 'is_delayed'
    
    X = df[features]
    y = df[target]
    
    # One-Hot Encoding for categorical variables
    X_encoded = pd.get_dummies(X, columns=['warehouse_id', 'category', 'supplier_id'], drop_first=True)
    
    # 3. Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X_encoded, y, test_size=0.2, random_state=42)
    
    # 4. Model Training (Random Forest)
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
    model.fit(X_train, y_train)
    
    # 5. Evaluation
    y_pred = model.predict(X_test)
    print("\nModel Evaluation:")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    # 6. Save Model
    joblib.dump(model, '../data/processed/delay_prediction_model.pkl')
    print("\nModel saved to data/processed/delay_prediction_model.pkl")
    
    # Note: Feature columns need to be saved as well for future inference to match OHE shapes
    joblib.dump(list(X_encoded.columns), '../data/processed/model_features.pkl')

if __name__ == "__main__":
    predict_delays()
