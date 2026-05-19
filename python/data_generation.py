import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# Create directories if they don't exist
os.makedirs('../data/raw', exist_ok=True)
os.makedirs('../data/processed', exist_ok=True)

# Set random seed for reproducibility
np.random.seed(42)

def generate_suppliers(num_suppliers=50):
    supplier_ids = [f'SUP-{i:03d}' for i in range(1, num_suppliers + 1)]
    names = [f'Supplier_{i}' for i in range(1, num_suppliers + 1)]
    locations = np.random.choice(['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'London', 'Berlin', 'Tokyo'], num_suppliers)
    ratings = np.round(np.random.uniform(2.5, 5.0, num_suppliers), 1)
    
    df = pd.DataFrame({
        'supplier_id': supplier_ids,
        'supplier_name': names,
        'location': locations,
        'rating': ratings
    })
    return df

def generate_warehouses(num_warehouses=10):
    warehouse_ids = [f'WH-{i:02d}' for i in range(1, num_warehouses + 1)]
    locations = np.random.choice(['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix'], num_warehouses)
    capacities = np.random.randint(10000, 50000, num_warehouses)
    
    df = pd.DataFrame({
        'warehouse_id': warehouse_ids,
        'location': locations,
        'capacity': capacities
    })
    return df

def generate_inventory(warehouses_df, suppliers_df, num_products=200):
    product_ids = [f'PRD-{i:04d}' for i in range(1, num_products + 1)]
    categories = np.random.choice(['Electronics', 'Clothing', 'Home Appliances', 'Furniture', 'Toys'], num_products)
    unit_costs = np.round(np.random.uniform(10, 500, num_products), 2)
    unit_prices = np.round(unit_costs * np.random.uniform(1.2, 2.5, num_products), 2)
    
    # Expand products across warehouses
    inventory_data = []
    for wh_id in warehouses_df['warehouse_id']:
        for prd_id in np.random.choice(product_ids, size=int(num_products * 0.8), replace=False):
            supplier_id = np.random.choice(suppliers_df['supplier_id'])
            stock_level = np.random.randint(0, 1000)
            reorder_point = np.random.randint(50, 200)
            
            idx = product_ids.index(prd_id)
            inventory_data.append([
                prd_id, wh_id, supplier_id, categories[idx], unit_costs[idx], unit_prices[idx], stock_level, reorder_point
            ])
            
    df = pd.DataFrame(inventory_data, columns=[
        'product_id', 'warehouse_id', 'supplier_id', 'category', 'unit_cost', 'unit_price', 'stock_level', 'reorder_point'
    ])
    return df

def generate_orders(inventory_df, num_orders=10000):
    order_ids = [f'ORD-{i:06d}' for i in range(1, num_orders + 1)]
    product_ids = np.random.choice(inventory_df['product_id'], num_orders)
    
    # Match warehouse based on product
    warehouse_ids = []
    unit_prices = []
    for pid in product_ids:
        wh_opts = inventory_df[inventory_df['product_id'] == pid]
        if not wh_opts.empty:
            chosen = wh_opts.iloc[np.random.randint(len(wh_opts))]
            warehouse_ids.append(chosen['warehouse_id'])
            unit_prices.append(chosen['unit_price'])
        else:
            warehouse_ids.append(np.nan)
            unit_prices.append(np.nan)
            
    quantities = np.random.randint(1, 50, num_orders)
    
    # Dates
    start_date = datetime(2023, 1, 1)
    order_dates = [start_date + timedelta(days=np.random.randint(0, 365), hours=np.random.randint(0, 24)) for _ in range(num_orders)]
    
    expected_delivery_dates = [od + timedelta(days=np.random.randint(2, 7)) for od in order_dates]
    
    # Actual delivery dates (some are delayed, some early, some not delivered)
    actual_delivery_dates = []
    status = []
    for od, ed in zip(order_dates, expected_delivery_dates):
        rand_val = random.random()
        if rand_val < 0.1: # 10% Cancelled
            actual_delivery_dates.append(pd.NaT)
            status.append('Cancelled')
        elif rand_val < 0.25: # 15% Delayed
            actual_delivery_dates.append(ed + timedelta(days=np.random.randint(1, 10)))
            status.append('Delivered')
        elif rand_val < 0.30: # 5% In Transit
            actual_delivery_dates.append(pd.NaT)
            status.append('In Transit')
        else: # 70% On Time or Early
            actual_delivery_dates.append(ed - timedelta(days=np.random.randint(0, 2)))
            status.append('Delivered')
            
    df = pd.DataFrame({
        'order_id': order_ids,
        'product_id': product_ids,
        'warehouse_id': warehouse_ids,
        'order_date': order_dates,
        'expected_delivery_date': expected_delivery_dates,
        'actual_delivery_date': actual_delivery_dates,
        'quantity': quantities,
        'unit_price': unit_prices,
        'status': status
    })
    
    # Introduce some missing values randomly for data cleaning practice
    missing_indices = np.random.choice(df.index, size=int(num_orders * 0.05), replace=False)
    df.loc[missing_indices, 'quantity'] = np.nan
    
    return df

if __name__ == "__main__":
    print("Generating synthetic datasets...")
    suppliers = generate_suppliers()
    warehouses = generate_warehouses()
    inventory = generate_inventory(warehouses, suppliers)
    orders = generate_orders(inventory)
    
    suppliers.to_csv('../data/raw/suppliers.csv', index=False)
    warehouses.to_csv('../data/raw/warehouses.csv', index=False)
    inventory.to_csv('../data/raw/inventory.csv', index=False)
    orders.to_csv('../data/raw/orders.csv', index=False)
    print("Data generation complete! Files saved to data/raw/")
