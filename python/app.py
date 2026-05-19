import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Supply Chain Dashboard", layout="wide")

st.title("📦 Supply Chain & Inventory Analytics Dashboard")
st.markdown("This is a local hosted web dashboard visualizing our generated supply chain data.")

# Load Data
@st.cache_data
def load_data():
    try:
        orders = pd.read_csv('../data/processed/orders_clean.csv')
        inventory = pd.read_csv('../data/processed/inventory_clean.csv')
        return orders, inventory
    except FileNotFoundError:
        st.error("Data files not found. Please run data generation scripts first.")
        return pd.DataFrame(), pd.DataFrame()

orders, inventory = load_data()

if not orders.empty and not inventory.empty:
    # 1. KPIs
    st.subheader("Executive KPIs")
    col1, col2, col3, col4 = st.columns(4)
    
    total_revenue = orders[orders['status'] == 'Delivered']['total_amount'].sum()
    total_orders = len(orders)
    delayed_orders = len(orders[orders['is_delayed'] == 1])
    success_rate = (len(orders[orders['status'] == 'Delivered']) - delayed_orders) / len(orders[orders['status'] == 'Delivered']) * 100 if len(orders[orders['status'] == 'Delivered']) > 0 else 0
    
    col1.metric("Total Revenue", f"${total_revenue:,.2f}")
    col2.metric("Total Orders", f"{total_orders:,}")
    col3.metric("Delivery Success Rate", f"{success_rate:.2f}%")
    col4.metric("Total Inventory Value", f"${inventory['inventory_value'].sum():,.2f}")
    
    st.markdown("---")
    
    # 2. Charts
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.subheader("Order Status Breakdown")
        status_counts = orders['status'].value_counts().reset_index()
        status_counts.columns = ['Status', 'Count']
        fig1 = px.pie(status_counts, values='Count', names='Status', hole=0.4, color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig1, use_container_width=True)
        
    with col_chart2:
        st.subheader("Inventory Value by Category")
        inv_cat = inventory.groupby('category')['inventory_value'].sum().reset_index()
        fig2 = px.bar(inv_cat, x='category', y='inventory_value', text_auto='.2s', color='category')
        st.plotly_chart(fig2, use_container_width=True)
        
    st.markdown("---")
    
    st.subheader("Delay Analysis by Warehouse")
    # Merge for warehouse analysis
    delay_by_wh = orders.groupby('warehouse_id')['is_delayed'].mean().reset_index()
    delay_by_wh['is_delayed'] = delay_by_wh['is_delayed'] * 100 # Convert to percentage
    fig3 = px.bar(delay_by_wh, x='warehouse_id', y='is_delayed', labels={'is_delayed': 'Delay Percentage (%)', 'warehouse_id': 'Warehouse ID'})
    st.plotly_chart(fig3, use_container_width=True)
