
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="InsightIQ | Retail Analytics",
    page_icon="📊",
    layout="wide"
)

# Custom Styling
st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    .main-title {
        font-size: 38px;
        font-weight: 800;
        color: #172554;
        margin-bottom: 0px;
    }
    .sub-title {
        color: #64748b;
        font-size: 16px;
        margin-bottom: 25px;
    }
    div[data-testid="stMetric"] {
        background: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 3px 10px rgba(0,0,0,0.04);
    }
    h2 {
        color: #172554;
    }
</style>
""", unsafe_allow_html=True)

# Load Dataset
@st.cache_data
def load_data():
    data = pd.read_csv(
        "data/Sample - Superstore.csv",
        encoding="latin1"
    )
    data["Order Date"] = pd.to_datetime(data["Order Date"])
    return data

df = load_data()

# Header
st.markdown(
    '<div class="main-title">📊 InsightIQ</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="sub-title">Retail Sales Analytics Dashboard | Business Performance Overview</div>',
    unsafe_allow_html=True
)

st.divider()

# Calculate KPIs
total_sales = df["Sales"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()
total_profit = df["Profit"].sum()

# KPI Cards
st.subheader("📌 Business Performance")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Customers", f"{total_customers:,}")
col4.metric("Quantity Sold", f"{total_quantity:,}")
col5.metric("Total Profit", f"${total_profit:,.2f}")

st.divider()

# Monthly Sales Trend
st.subheader("📈 Monthly Sales Trend")

monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)

monthly_sales["Order Date"] = monthly_sales["Order Date"].astype(str)

fig1 = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    markers=True,
    title="Monthly Revenue Performance"
)

fig1.update_traces(line=dict(width=3))
fig1.update_layout(
    template="plotly_white",
    xaxis_title="Month",
    yaxis_title="Sales ($)",
    hovermode="x unified"
)

st.plotly_chart(fig1, use_container_width=True)

# Category and Region Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("🛍️ Category-wise Sales")

    category_sales = (
        df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="Sales by Product Category",
        text_auto=".2s"
    )

    fig2.update_layout(
        template="plotly_white",
        showlegend=False,
        xaxis_title="Category",
        yaxis_title="Sales ($)"
    )

    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.subheader("🌎 Region-wise Sales")

    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig3 = px.bar(
        region_sales,
        x="Region",
        y="Sales",
        color="Region",
        title="Sales by Region",
        text_auto=".2s"
    )

    fig3.update_layout(
        template="plotly_white",
        showlegend=False,
        xaxis_title="Region",
        yaxis_title="Sales ($)"
    )

    st.plotly_chart(fig3, use_container_width=True)

# Footer
st.divider()

st.markdown(
    "<center><b>InsightIQ – Retail Sales Analytics</b><br>",
    unsafe_allow_html=True
)
