import streamlit as st
import pandas as pd

st.set_page_config(page_title="Yarn Cost Estimator", page_icon="🧶")
st.title("🧶 Yarn Cost Estimator")
st.write("Calculate Total Yarn Cost per kg from Raw Fiber Price, Waste % & Spinning Cost | Roll No: 25TE016")

# --- Inputs ---
fiber_price = st.number_input("1. Raw Fiber Price (Rs. per kg)", min_value=0.0, value=450.0, step=10.0)
waste = st.slider("2. Waste % (during spinning)", min_value=0.0, max_value=30.0, value=8.0, step=0.5)
conversion = st.number_input("3. Spinning Conversion Cost (Rs. per kg)", min_value=0.0, value=120.0, step=5.0)
yarn_type = st.selectbox("4. Select Yarn Type", ["Cotton Carded", "Cotton Combed", "Polyester", "PC Blend", "Viscose"])

if st.button("Calculate Yarn Cost"):
    # --- Textile Logic ---
    # Waste ki wajah se 1 kg yarn ke liye zyada fiber chahiye
    fiber_needed = 1 / (1 - waste / 100)
    raw_cost = fiber_price * fiber_needed
    total_cost = raw_cost + conversion

    st.success(f"Total Yarn Cost for {yarn_type}: Rs. {total_cost:.2f} per kg")

    col1, col2, col3 = st.columns(3)
    col1.metric("🧵 Fiber Needed", f"{fiber_needed:.3f} kg")
    col2.metric("💰 Raw Fiber Cost", f"Rs. {raw_cost:.2f}")
    col3.metric("🏭 Total Cost / kg", f"Rs. {total_cost:.2f}")

    # --- Cost Breakdown Chart ---
    st.subheader("📊 Cost Breakdown Chart")
    data = pd.DataFrame({
        "Cost Type": ["Raw Fiber Cost", "Spinning Conversion Cost"],
        "Cost (Rs.)": [raw_cost, conversion]
    })
    st.bar_chart(data.set_index("Cost Type"))

    st.info(f"**Formula:** Fiber Needed = 1 / (1 - Waste%) = {fiber_needed:.3f} kg | Total = Raw Cost (Rs. {raw_cost:.2f}) + Conversion (Rs. {conversion:.2f}) = Rs. {total_cost:.2f}")

st.markdown("---")
st.subheader("⚠️ Responsible AI & Limitations Note")
st.write("This app uses a standard textbook cost formula, not actual mill costing. Actual cost may vary by fiber quality, machine efficiency, labour, electricity, and market price. Waste % changes with cotton quality and spinning system. This tool is for learning purpose only. Do not use for commercial costing without expert verification.")
st.caption("Course: AI234 | Student: 25TE016 | Yarn Cost Estimator")
