# Power BI Dashboard Design Guide

This document outlines the layout, visual types, and interactions for the 5 pages of the Supply Chain & Inventory Analytics Dashboard.

## 1. Executive Overview
**Purpose**: High-level snapshot of overall business performance for C-suite executives.

- **KPI Cards (Top Row)**:
  - Total Revenue (with YOY % change)
  - Total Orders
  - Delivery Success Rate (%)
  - Overall Inventory Value
- **Line Chart**: Revenue & Order Volume Over Time (Monthly trend).
- **Map Visual**: Order density and fulfillment rates across different regions/warehouses.
- **Donut Chart**: Order Status Breakdown (Delivered, Delayed, Cancelled, In Transit).
- **Slicers (Left Panel)**: Year, Quarter, Month, Product Category.

## 2. Inventory Dashboard
**Purpose**: Deep dive into stock levels, turnover, and reordering needs.

- **KPI Cards**:
  - Inventory Turnover Ratio
  - Total Items Needing Reorder
  - Capital Tied in Inventory ($)
- **Bar Chart**: Stock Level vs. Reorder Point by Product Category.
- **Table Matrix**: Detailed view of products needing immediate reorder (Product ID, Current Stock, Reorder Point, Supplier ID, Estimated Reorder Cost).
- **Treemap**: Inventory Value by Category (larger boxes = higher value tied up).
- **Slicers**: Warehouse Location, Category, Needs Reorder (Yes/No).

## 3. Supplier Performance Dashboard
**Purpose**: Evaluate supplier efficiency and reliability.

- **KPI Cards**:
  - Average Supplier Rating
  - Average Supplier Defect/Delay Rate
  - Total Active Suppliers
- **Scatter Plot**: Supplier Rating (Y-axis) vs. Delay Rate (X-axis). *Insight: Identifies high-rated but slow suppliers, or fast but low-rated ones.*
- **Clustered Bar Chart**: Number of Orders Supplied vs. Number of Delayed Orders per Supplier.
- **Table Visual**: Top 10 Worst Performing Suppliers (by delay percentage and total impacted orders).
- **Slicers**: Supplier Location, Rating Range.

## 4. Logistics & Delivery Dashboard
**Purpose**: Track shipping efficiency and pinpoint bottleneck regions.

- **KPI Cards**:
  - Average Delivery Delay (Days)
  - Total Delayed Orders
  - On-Time Delivery Rate (%)
- **Area Chart**: Trend of Average Delivery Delays over time (detecting seasonality in logistics issues).
- **Decomposition Tree**: Analyze 'Delay Percentage' broken down by -> Warehouse -> Category -> Supplier.
- **Map Visual**: Heatmap of delivery delays based on destination or originating warehouse.
- **Slicers**: Status, Warehouse, Order Date Range.

## 5. Warehouse Efficiency Dashboard
**Purpose**: Monitor space utilization and operational capacity.

- **KPI Cards**:
  - Average Warehouse Utilization %
  - Total Warehouses
  - Most Over-utilized Warehouse (Dynamic text measure)
- **Gauge Charts**: Capacity Utilization % per individual Warehouse (Target: < 85%).
- **Stacked Column Chart**: Total Stock vs Total Capacity by Warehouse.
- **Matrix Visual**: Profitability per Warehouse (Revenue generated from orders fulfilled by each warehouse).
- **Slicers**: Warehouse ID, Category.

---

### Design Best Practices:
- **Theme**: Use a corporate, clean color palette (e.g., Dark Blue headers, crisp white backgrounds, conditional formatting with Red/Green/Yellow).
- **Navigation**: Include a consistent sidebar or top navigation bar on every page with bookmark buttons linking to other pages.
- **Tooltips**: Create custom report page tooltips for charts (e.g., hovering over a warehouse on the map shows its exact capacity and utilization).
