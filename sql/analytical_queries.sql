-- Supply Chain & Inventory Analytics
-- Advanced SQL Queries for Business Insights

USE supply_chain_db;

-- ---------------------------------------------------------
-- 1. Inventory Optimization Analysis
-- ---------------------------------------------------------

-- 1.1 Identify Products that Need Immediate Reordering
-- Filters products where current stock is below reorder point and Calculates reorder cost
SELECT 
    i.product_id,
    i.category,
    i.stock_level,
    i.reorder_point,
    s.supplier_name,
    (i.reorder_point - i.stock_level) * i.unit_cost AS estimated_reorder_cost
FROM inventory i
JOIN suppliers s ON i.supplier_id = s.supplier_id
WHERE i.needs_reorder = TRUE
ORDER BY estimated_reorder_cost DESC;

-- 1.2 Inventory Turnover Ratio (Simplified Proxy)
-- Calculates Total Sales Value / Average Inventory Value per Category
WITH CategorySales AS (
    SELECT 
        i.category,
        SUM(o.total_amount) as total_sales
    FROM orders o
    JOIN inventory i ON o.product_id = i.product_id AND o.warehouse_id = i.warehouse_id
    WHERE o.status = 'Delivered'
    GROUP BY i.category
),
CategoryInventory AS (
    SELECT 
        category,
        SUM(inventory_value) as total_inventory_value
    FROM inventory
    GROUP BY category
)
SELECT 
    cs.category,
    cs.total_sales,
    ci.total_inventory_value,
    (cs.total_sales / NULLIF(ci.total_inventory_value, 0)) AS turnover_ratio
FROM CategorySales cs
JOIN CategoryInventory ci ON cs.category = ci.category
ORDER BY turnover_ratio DESC;


-- ---------------------------------------------------------
-- 2. Logistics & Delivery Performance
-- ---------------------------------------------------------

-- 2.1 Delivery Delay Analysis by Warehouse
-- Calculates the percentage of delayed orders per warehouse
SELECT 
    w.location AS warehouse_location,
    COUNT(o.order_id) AS total_orders,
    SUM(o.is_delayed) AS delayed_orders,
    ROUND((SUM(o.is_delayed) / COUNT(o.order_id)) * 100, 2) AS delay_percentage,
    AVG(o.delivery_delay_days) AS avg_delay_days
FROM orders o
JOIN warehouses w ON o.warehouse_id = w.warehouse_id
WHERE o.status = 'Delivered'
GROUP BY w.location
ORDER BY delay_percentage DESC;


-- ---------------------------------------------------------
-- 3. Supplier Performance & Efficiency
-- ---------------------------------------------------------

-- 3.1 Supplier Reliability Score (Based on Delays & Ratings)
-- Ranks suppliers using Window Functions based on delay impact on their supplied products
WITH SupplierDelays AS (
    SELECT 
        i.supplier_id,
        COUNT(o.order_id) as total_orders_supplied,
        SUM(o.is_delayed) as delayed_orders
    FROM orders o
    JOIN inventory i ON o.product_id = i.product_id AND o.warehouse_id = i.warehouse_id
    GROUP BY i.supplier_id
)
SELECT 
    s.supplier_name,
    s.rating AS actual_rating,
    sd.total_orders_supplied,
    sd.delayed_orders,
    ROUND((sd.delayed_orders / sd.total_orders_supplied) * 100, 2) AS defect_rate_percentage,
    RANK() OVER(ORDER BY (sd.delayed_orders / sd.total_orders_supplied) ASC) AS reliability_rank
FROM SupplierDelays sd
JOIN suppliers s ON sd.supplier_id = s.supplier_id
WHERE sd.total_orders_supplied > 50;


-- ---------------------------------------------------------
-- 4. Warehouse Utilization & Operational Efficiency
-- ---------------------------------------------------------

-- 4.1 Warehouse Capacity Utilization
-- Calculates current utilized capacity vs total capacity
WITH WarehouseStock AS (
    SELECT 
        warehouse_id,
        SUM(stock_level) AS current_total_stock
    FROM inventory
    GROUP BY warehouse_id
)
SELECT 
    w.warehouse_id,
    w.location,
    w.capacity,
    ws.current_total_stock,
    ROUND((ws.current_total_stock / w.capacity) * 100, 2) AS utilization_percentage
FROM warehouses w
JOIN WarehouseStock ws ON w.warehouse_id = ws.warehouse_id
ORDER BY utilization_percentage DESC;

-- 4.2 Most Profitable Product Categories per Warehouse using CTE and Partitioning
WITH RankedCategories AS (
    SELECT 
        o.warehouse_id,
        i.category,
        SUM(o.total_amount) AS revenue,
        RANK() OVER(PARTITION BY o.warehouse_id ORDER BY SUM(o.total_amount) DESC) as category_rank
    FROM orders o
    JOIN inventory i ON o.product_id = i.product_id AND o.warehouse_id = i.warehouse_id
    WHERE o.status = 'Delivered'
    GROUP BY o.warehouse_id, i.category
)
SELECT 
    w.location,
    rc.category,
    rc.revenue
FROM RankedCategories rc
JOIN warehouses w ON rc.warehouse_id = w.warehouse_id
WHERE rc.category_rank = 1;
