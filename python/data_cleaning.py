import pandas as pd
import numpy as np

def clean_data():
    print("Starting data cleaning process...")
    
    # Load raw data
    try:
        orders = pd.read_csv('../data/raw/orders.csv')
        inventory = pd.read_csv('../data/raw/inventory.csv')
        suppliers = pd.read_csv('../data/raw/suppliers.csv')
        warehouses = pd.read_csv('../data/raw/warehouses.csv')
    except FileNotFoundError as e:
        print(f"Error loading files: {e}")
        return

    # 1. Clean Orders Data
    print("Cleaning Orders data...")
    # Fill missing quantities with the median quantity
    orders['quantity'] = orders['quantity'].fillna(orders['quantity'].median())
    
    # Convert dates to datetime objects
    orders['order_date'] = pd.to_datetime(orders['order_date'])
    orders['expected_delivery_date'] = pd.to_datetime(orders['expected_delivery_date'])
    orders['actual_delivery_date'] = pd.to_datetime(orders['actual_delivery_date'])
    
    # Calculate delivery delay in days (if delivered)
    orders['delivery_delay_days'] = (orders['actual_delivery_date'] - orders['expected_delivery_date']).dt.days
    
    # Create a binary column for delayed orders (1 if delayed > 0, else 0)
    orders['is_delayed'] = np.where(orders['delivery_delay_days'] > 0, 1, 0)
    
    # Calculate Total Amount
    orders['total_amount'] = orders['quantity'] * orders['unit_price']
    
    # 2. Clean Inventory Data
    print("Cleaning Inventory data...")
    # Ensure no negative stock levels
    inventory['stock_level'] = inventory['stock_level'].clip(lower=0)
    
    # Flag items that need reordering
    inventory['needs_reorder'] = np.where(inventory['stock_level'] <= inventory['reorder_point'], 1, 0)
    
    # Calculate Inventory Value
    inventory['inventory_value'] = inventory['stock_level'] * inventory['unit_cost']

    # 3. Save Processed Data
    orders.to_csv('../data/processed/orders_clean.csv', index=False)
    inventory.to_csv('../data/processed/inventory_clean.csv', index=False)
    suppliers.to_csv('../data/processed/suppliers_clean.csv', index=False)
    warehouses.to_csv('../data/processed/warehouses_clean.csv', index=False)
    
    print("Data cleaning complete! Cleaned files saved to data/processed/")

if __name__ == "__main__":
    clean_data()
