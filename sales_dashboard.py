import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE ----------------
st.set_page_config(
    page_title="Advanced Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------- TITLE ----------------
st.title("📊 Advanced Sales Dashboard")
st.write("Interactive business insights dashboard.")

# ---------------- FILE UPLOAD ----------------
uploaded_file = st.sidebar.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    data = {
        "Month": ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
        "Sales": [12000,15000,18000,17000,21000,25000,23000,26000,24000,28000,30000,32000],
        "Profit": [3000,4000,5000,4500,6000,7500,6800,8000,7200,9000,9800,10500],
        "Orders": [120,135,160,150,180,210,195,220,205,240,260,280],
        "Category": [
            "Electronics","Fashion","Electronics","Furniture",
            "Fashion","Electronics","Furniture","Fashion",
            "Electronics","Furniture","Fashion","Electronics"
        ]
    }
    df = pd.DataFrame(data)

# ---------------- MONTH ORDER FIX ----------------
month_order = ["Jan","Feb","Mar","Apr","May","Jun",
               "Jul","Aug","Sep","Oct","Nov","Dec"]

df["Month"] = pd.Categorical(
    df["Month"],
    categories=month_order,
    ordered=True
)

# ---------------- FILTER ----------------
st.sidebar.header("Filters")

months = st.sidebar.multiselect(
    "Select Month",
    options=month_order,
    default=month_order
)

df = df[df["Month"].isin(months)]
df = df.sort_values("Month")

# ---------------- HANDLE EMPTY FILTER ----------------
if df.empty:
    st.warning("Please select at least one month.")
    st.stop()

# ---------------- KPIs ----------------
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Orders"].sum()

growth = 0
if len(df) > 1:
    first = df["Sales"].iloc[0]
    last = df["Sales"].iloc[-1]
    growth = ((last - first) / first) * 100

top_category = df.groupby("Category")["Sales"].sum().idxmax()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("💰 Total Sales", f"₹{total_sales:,}")
col2.metric("📈 Total Profit", f"₹{total_profit:,}")
col3.metric("🛒 Orders", f"{total_orders:,}")
col4.metric("🚀 Growth %", f"{growth:.1f}%")
col5.metric("🏆 Top Category", top_category)

# ---------------- CHART 1 ----------------
st.subheader("📊 Monthly Sales")

fig1 = px.bar(
    df,
    x="Month",
    y="Sales",
    color="Category",
    text="Sales",
    category_orders={"Month": month_order},
    template="plotly_dark"
)

fig1.update_traces(textposition="outside")
fig1.update_layout(height=500)

st.plotly_chart(fig1, use_container_width=True)

# ---------------- CHART 2 ----------------
st.subheader("📈 Sales vs Profit")

fig2 = px.line(
    df,
    x="Month",
    y=["Sales", "Profit"],
    markers=True,
    category_orders={"Month": month_order},
    template="plotly_dark"
)

fig2.update_layout(height=500)

st.plotly_chart(fig2, use_container_width=True)

# ---------------- CHART 3 ----------------
st.subheader("🥧 Sales by Category")

category_sales = df.groupby("Category")["Sales"].sum().reset_index()

fig3 = px.pie(
    category_sales,
    names="Category",
    values="Sales",
    hole=0.4,
    template="plotly_dark"
)

fig3.update_layout(height=500)

st.plotly_chart(fig3, use_container_width=True)

# ---------------- TABLE ----------------
st.subheader("📋 Dataset")
st.dataframe(df, use_container_width=True)

# ---------------- DOWNLOAD ----------------
csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Data",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)