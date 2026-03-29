import streamlit as st
import pandas as pd
from datetime import datetime

# Page Settings
st.set_page_config(page_title="Samadhan Wines PRO", layout="centered")

# --- DATABASE (Demo Data) ---
# Asliyat mein ye data aapki Google Sheet ya SQL se aayega
if 'inventory' not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"Barcode": "890123456", "Brand": "Royal Stag", "Size": "750ml", "Opening": 20, "Added": 0, "MRP": 920, "Cost": 750},
        {"Barcode": "890654321", "Brand": "Kingfisher Ultra", "Size": "650ml", "Opening": 48, "Added": 24, "MRP": 210, "Cost": 170},
        {"Barcode": "890111222", "Brand": "Sula Shiraz", "Size": "750ml", "Opening": 12, "Added": 0, "MRP": 1100, "Cost": 900}
    ])

st.title("🍷 Samadhan Wines Inventory")
st.markdown("---")

# --- 1. SCANNER & ENTRY ---
st.header("📱 Closing Entry (Scan)")
scanned_code = st.text_input("Scan Barcode Here (Use Mobile Camera)", placeholder="Click & Scan...")

if scanned_code:
    # Check if brand exists
    item = st.session_state.inventory[st.session_state.inventory['Barcode'] == scanned_code]
    
    if not item.empty:
        st.success(f"Brand Found: **{item['Brand'].values[0]}** ({item['Size'].values[0]})")
        
        closing_qty = st.number_input("Enter Closing Bottle Count", min_value=0, step=1)
        
        if st.button("Submit & Calculate Sale"):
            # Calculation Logic
            opening = item['Opening'].values[0]
            added = item['Added'].values[0]
            total_stock = opening + added
            sale_qty = total_stock - closing_qty
            
            if sale_qty < 0:
                st.error("Error: Closing stock cannot be more than total stock!")
            else:
                profit = sale_qty * (item['MRP'].values[0] - item['Cost'].values[0])
                total_sale_amt = sale_qty * item['MRP'].values[0]
                
                st.balloons()
                st.info(f"📊 **Sale Report for Today:**\n\n"
                        f"Sold: {sale_qty} Bottles\n\n"
                        f"Total Sale: ₹{total_sale_amt}\n\n"
                        f"**Net Profit: ₹{profit}**")
    else:
        st.error("Barcode not recognized! Please add this brand to Master Sheet.")

# --- 2. STOCK VIEW ---
st.markdown("---")
st.header("📊 Current Stock Status")
st.table(st.session_state.inventory[['Brand', 'Size', 'Opening', 'Added', 'MRP']])

# --- 3. EXPENSES ---
st.sidebar.header("💸 Daily Expenses")
exp_name = st.sidebar.text_input("Expense Name")
exp_amt = st.sidebar.number_input("Amount", min_value=0)
if st.sidebar.button("Add Expense"):
    st.sidebar.write(f"Added: {exp_name} - ₹{exp_amt}")
