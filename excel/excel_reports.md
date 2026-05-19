# Advanced Excel Reporting Guidelines

This guide details how to create advanced Excel reports complementing the Supply Chain & Inventory Analytics project.

## 1. Connecting Data (Power Query)
Instead of static CSVs, connect your Excel workbook to the cleaned data using Power Query:
1. Go to `Data > Get Data > From File > From Text/CSV`.
2. Import `orders_clean.csv`, `inventory_clean.csv`, `suppliers_clean.csv`, and `warehouses_clean.csv`.
3. In Power Query, establish relationships by Merging queries (e.g., Merge Orders with Inventory on `product_id` and `warehouse_id`).
4. Load the data into the **Data Model** (Power Pivot) rather than just a worksheet to handle large volumes (10,000+ rows).

## 2. Advanced Pivot Tables

### Report A: Supplier Scorecard
- **Rows**: `supplier_name`
- **Values**: 
  - Count of `order_id` (Total Orders)
  - Sum of `is_delayed` (Delayed Orders)
  - Calculated Field: `Delay % = Sum of is_delayed / Count of order_id`
- **Formatting**: Apply Conditional Formatting (Color Scales) on the `Delay %` column (Red for high %, Green for low %).

### Report B: Inventory Aging & Reorder Needs
- **Rows**: `category`, then `product_id`
- **Values**: 
  - Sum of `stock_level`
  - Sum of `reorder_point`
  - Sum of `needs_reorder`
- **Filters**: `needs_reorder = 1`
- **Action**: Use this pivot table to generate a weekly automated email using VBA/Power Automate for the procurement team.

## 3. Excel Dashboards (Using Pivot Charts)
Create a centralized `Dashboard` tab:
1. **Dynamic Slicers**: Add slicers for `Year`, `Month`, and `Warehouse Location`. Connect these slicers to *multiple* pivot tables via `Report Connections`.
2. **Timeline Slicer**: Add a Timeline slicer connected to `order_date` for smooth, visual date filtering.
3. **Charts to Include**:
   - Pivot Line Chart: Revenue Trend.
   - Pivot Bar Chart: Top 5 Product Categories by Revenue.
   - Combo Chart: Total Orders (Columns) and Delivery Success Rate (Line on Secondary Axis).

## 4. Advanced Formulas (For Ad-hoc Analysis)

**VLOOKUP / XLOOKUP Example**:
Quickly find supplier contact info or rating based on an inputted Supplier ID.
```excel
=XLOOKUP(A2, suppliers[supplier_id], suppliers[rating], "Not Found")
```

**INDEX/MATCH with Multiple Criteria**:
Finding the exact unit cost for a specific product at a specific warehouse.
```excel
=INDEX(inventory[unit_cost], MATCH(1, (inventory[product_id]=F2)*(inventory[warehouse_id]=G2), 0))
```
*(Note: Requires Ctrl+Shift+Enter in older Excel versions, or works natively in Excel 365).*

**SUMIFS Example**:
Calculate total revenue for 'Electronics' at 'WH-01'.
```excel
=SUMIFS(orders_clean[total_amount], orders_clean[category], "Electronics", orders_clean[warehouse_id], "WH-01")
```
