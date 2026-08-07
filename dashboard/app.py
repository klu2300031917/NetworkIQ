import streamlit as st
import pandas as pd
import numpy as np

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.sidebar.title("📦 NetworkIQ")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Transfer Recommendations",
        "AI Insights",
        "🤖 AI Supply Chain Assistant"
    ]
)

st.title("📦 NetworkIQ - Inventory Optimization Dashboard")
st.markdown("### AI Powered Inventory Placement & Transfer Recommendation System")

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------
df = pd.read_csv("data/store_sales_data (2).csv")

# ---------------------------------------------------
# SIMULATE INVENTORY (Hackathon MVP)
# ---------------------------------------------------
np.random.seed(42)

df["Current Stock"] = (
    df["Quantity"] + np.random.randint(-5, 6, len(df))
).clip(lower=0)

df["Demand"] = df["Quantity"]

df["Transfer Qty"] = (
    df["Demand"] - df["Current Stock"]
).clip(lower=0)

df["Priority"] = np.where(
    df["Transfer Qty"] >= 4,
    "High",
    np.where(
        df["Transfer Qty"] >= 2,
        "Medium",
        "Low"
    )
)

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------
st.sidebar.title("🔍 Filters")

region = st.sidebar.selectbox(
    "Region",
    ["All"] + sorted(df["Region"].unique().tolist())
)

category = st.sidebar.selectbox(
    "Category",
    ["All"] + sorted(df["Category of Goods"].unique().tolist())
)

outlet = st.sidebar.selectbox(
    "Outlet Type",
    ["All"] + sorted(df["Outlet Type"].unique().tolist())
)

filtered_df = df.copy()

if region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == region
    ]

if category != "All":
    filtered_df = filtered_df[
        filtered_df["Category of Goods"] == category
    ]

if outlet != "All":
    filtered_df = filtered_df[
        filtered_df["Outlet Type"] == outlet
    ]

# ---------------------------------------------------
# KPI CARDS
# ---------------------------------------------------
k1, k2, k3, k4, k5, k6 = st.columns(6)

k1.metric("Products", len(filtered_df))
k2.metric("Transfers", (filtered_df["Transfer Qty"] > 0).sum())
k3.metric("Regions", filtered_df["Region"].nunique())
k4.metric("Sales", f"₹ {filtered_df['Sales'].sum():,.0f}")
k5.metric("Profit", f"₹ {filtered_df['Profit'].sum():,.0f}")
k6.metric("Quantity", int(filtered_df["Quantity"].sum()))

st.divider()

# ---------------------------------------------------
# CHARTS
# ---------------------------------------------------
c1, c2 = st.columns(2)

with c1:
    st.subheader("📊 Sales by Region")

    st.bar_chart(
        filtered_df.groupby("Region")["Sales"].sum()
    )

with c2:
    st.subheader("💰 Profit by Region")

    st.bar_chart(
        filtered_df.groupby("Region")["Profit"].sum()
    )

c3, c4 = st.columns(2)

with c3:
    st.subheader("📦 Quantity by Category")

    st.bar_chart(
        filtered_df.groupby("Category of Goods")["Quantity"].sum()
    )

with c4:
    st.subheader("🚚 Transfer Required by Region")

    transfer_chart = (
        filtered_df[filtered_df["Transfer Qty"] > 0]
        .groupby("Region")["Transfer Qty"]
        .sum()
    )

    st.bar_chart(transfer_chart)

st.divider()

# ---------------------------------------------------
# TRANSFER TABLE
# ---------------------------------------------------
st.subheader("🚚 Transfer Recommendations")

transfer_df = filtered_df[
    filtered_df["Transfer Qty"] > 0
][[
    "Product Name",
    "Region",
    "Outlet Type",
    "Demand",
    "Current Stock",
    "Transfer Qty",
    "Priority"
]]

st.dataframe(
    transfer_df,
    width="stretch"
)

st.divider()

# ---------------------------------------------------
# AI RECOMMENDATION
# ---------------------------------------------------
st.subheader("🤖 AI Recommendation")

if len(transfer_df):

    item = transfer_df.iloc[0]

    st.success(
        f"""
**Product:** {item['Product Name']}

**Region:** {item['Region']}

**Current Stock:** {item['Current Stock']}

**Demand:** {item['Demand']}

**Recommended Transfer:** {item['Transfer Qty']} units

**Priority:** {item['Priority']}

### Reason

Demand exceeds available stock.

Move inventory from a nearby outlet or warehouse with surplus stock to maintain product availability.
"""
    )

else:

    st.info("No transfer recommendations available.")

st.divider()

# ---------------------------------------------------
# AGENT STATUS
# ---------------------------------------------------
st.subheader("🤖 Multi-Agent Workflow")

a1, a2, a3, a4 = st.columns(4)

a1.success("Demand Agent\n\n✅ Completed")
a2.success("Inventory Agent\n\n✅ Completed")
a3.success("Transfer Agent\n\n✅ Completed")
a4.success("Audit Agent\n\n✅ Completed")

st.divider()

# ---------------------------------------------------
# BUSINESS IMPACT
# ---------------------------------------------------
st.subheader("📈 Business Impact")

b1, b2, b3 = st.columns(3)

b1.metric(
    "Transfers Planned",
    len(transfer_df)
)

b2.metric(
    "Products Available",
    f"{round((filtered_df['Current Stock']>0).mean()*100)}%"
)

b3.metric(
    "Estimated Savings",
    f"₹ {len(transfer_df)*500:,}"
)

st.divider()

# ---------------------------------------------------
# APPROVAL
# ---------------------------------------------------
if st.button("✅ Approve Transfer Plan"):

    st.success("Transfer Plan Approved Successfully!")

st.caption("NetworkIQ Hackathon MVP • AI Powered Inventory Optimization")
# ============================================================
# 🤖 AI SUPPLY CHAIN ASSISTANT
# ============================================================

if page == "🤖 AI Supply Chain Assistant":

    st.title("🤖 AI Supply Chain Assistant")

    st.markdown("""
Welcome to the AI Supply Chain Assistant.

You can ask questions about:

- 📦 Inventory
- 🚚 Stock Transfers
- 📈 Demand
- 💰 Profit
- 🌍 Region Analysis
- 📊 Sales
""")

    question = st.text_area(
        "Ask your question",
        placeholder="Example: Which region requires the highest stock transfer?"
    )

    if st.button("Ask AI"):

        if question.strip() == "":
            st.warning("Please enter a question.")
        else:

            st.info(f"Question: {question}")

            st.success("""
This is where the Gemini AI response will appear.

Example:

• West region has the highest transfer requirement.

• Furniture category has the highest inventory shortage.

• Recommended action:
Transfer stock from East warehouse to West region.
""")