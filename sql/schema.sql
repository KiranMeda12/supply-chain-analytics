-- Supply Chain & Inventory Analytics Database Schema

CREATE DATABASE IF NOT EXISTS supply_chain_db;
USE supply_chain_db;

-- 1. Suppliers Table
CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id VARCHAR(50) PRIMARY KEY,
    supplier_name VARCHAR(100) NOT NULL,
    location VARCHAR(100),
    rating DECIMAL(3, 2)
);

-- 2. Warehouses Table
CREATE TABLE IF NOT EXISTS warehouses (
    warehouse_id VARCHAR(50) PRIMARY KEY,
    location VARCHAR(100),
    capacity INT
);

-- 3. Inventory Table
CREATE TABLE IF NOT EXISTS inventory (
    product_id VARCHAR(50),
    warehouse_id VARCHAR(50),
    supplier_id VARCHAR(50),
    category VARCHAR(100),
    unit_cost DECIMAL(10, 2),
    unit_price DECIMAL(10, 2),
    stock_level INT,
    reorder_point INT,
    needs_reorder BOOLEAN,
    inventory_value DECIMAL(15, 2),
    PRIMARY KEY (product_id, warehouse_id),
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(warehouse_id),
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
);

-- 4. Orders Table
CREATE TABLE IF NOT EXISTS orders (
    order_id VARCHAR(50) PRIMARY KEY,
    product_id VARCHAR(50),
    warehouse_id VARCHAR(50),
    order_date DATETIME,
    expected_delivery_date DATETIME,
    actual_delivery_date DATETIME,
    quantity INT,
    unit_price DECIMAL(10, 2),
    total_amount DECIMAL(15, 2),
    status VARCHAR(50),
    delivery_delay_days INT,
    is_delayed BOOLEAN,
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(warehouse_id)
    -- Omitting foreign key for product_id as it is a composite key in inventory
);

-- Note: In a production environment, load data using LOAD DATA INFILE or an ETL tool.
-- Example:
-- LOAD DATA INFILE 'path/to/data/processed/suppliers_clean.csv' 
-- INTO TABLE suppliers 
-- FIELDS TERMINATED BY ',' 
-- ENCLOSED BY '"'
-- LINES TERMINATED BY '\n'
-- IGNORE 1 ROWS;
