# Power BI DAX Measures

Below is the complete list of DAX measures required for the Supply Chain & Inventory Analytics Power BI Dashboard.

## 1. Executive KPIs

**Total Revenue**
```dax
Total Revenue = SUM(Orders[total_amount])
```

**Total Orders**
```dax
Total Orders = COUNTROWS(Orders)
```

**Overall Delivery Success Rate**
```dax
Delivery Success Rate = 
DIVIDE(
    CALCULATE(COUNTROWS(Orders), Orders[is_delayed] = 0, Orders[status] = "Delivered"),
    CALCULATE(COUNTROWS(Orders), Orders[status] = "Delivered"),
    0
)
```

**Order Fulfillment Rate**
```dax
Order Fulfillment Rate = 
DIVIDE(
    CALCULATE(COUNTROWS(Orders), Orders[status] = "Delivered"),
    COUNTROWS(Orders),
    0
)
```

## 2. Inventory Analytics

**Total Inventory Value**
```dax
Total Inventory Value = SUM(Inventory[inventory_value])
```

**Items Needing Reorder**
```dax
Items Needing Reorder = CALCULATE(COUNTROWS(Inventory), Inventory[needs_reorder] = 1)
```

**Inventory Turnover Ratio**
```dax
Inventory Turnover Ratio = 
DIVIDE(
    [Total Revenue],
    [Total Inventory Value],
    0
)
```

## 3. Logistics & Delays

**Average Delivery Delay (Days)**
```dax
Avg Delivery Delay Days = AVERAGE(Orders[delivery_delay_days])
```

**Delayed Orders Count**
```dax
Delayed Orders = CALCULATE(COUNTROWS(Orders), Orders[is_delayed] = 1)
```

**Delay Percentage**
```dax
Delay Percentage = 
DIVIDE(
    [Delayed Orders],
    CALCULATE(COUNTROWS(Orders), Orders[status] = "Delivered"),
    0
)
```

## 4. Supplier Performance

**Average Supplier Rating**
```dax
Avg Supplier Rating = AVERAGE(Suppliers[rating])
```

**Supplier Defect Rate (Proxy by Delayed Orders)**
```dax
Supplier Defect Rate = 
DIVIDE(
    CALCULATE(COUNTROWS(Orders), Orders[is_delayed] = 1),
    CALCULATE(COUNTROWS(Orders), Orders[status] = "Delivered"),
    0
)
```

## 5. Warehouse Efficiency

**Warehouse Capacity Utilization %**
```dax
Warehouse Utilization % = 
VAR CurrentStock = SUM(Inventory[stock_level])
VAR MaxCapacity = MAX(Warehouses[capacity])
RETURN DIVIDE(CurrentStock, MaxCapacity, 0)
```

**Total Warehouses**
```dax
Total Warehouses = DISTINCTCOUNT(Warehouses[warehouse_id])
```

## Semantic Model Guidelines
Ensure the following relationships are established in your Power BI Model view:
1. `Orders[warehouse_id]` -> `Warehouses[warehouse_id]` (Many-to-One)
2. `Orders[product_id]` -> `Inventory[product_id]` (Many-to-Many, filter down) *Consider a separate Products dimension table in a true Star Schema*.
3. `Inventory[supplier_id]` -> `Suppliers[supplier_id]` (Many-to-One)
4. Create a dedicated `Calendar Date Table` linked to `Orders[order_date]` for time intelligence (YTD, MTD calculations).
