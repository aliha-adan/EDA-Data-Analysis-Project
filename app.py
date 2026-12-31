
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Retail Sales EDA Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# 2. CUSTOM DESIGN
# ----------------------------------

st.markdown("""
<style>
.main {
    background-color: #F5F7FB;
}
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}
h1 {
    color: #17365D;
}
h2, h3 {
    color: #24476B;
}
</style>
""", unsafe_allow_html=True)

sns.set_theme(style="whitegrid")

# ----------------------------------
# 3. LOAD DATASET
# ----------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv("data/cleaned_retail_sales.csv")
    data["Order_Date"] = pd.to_datetime(data["Order_Date"])
    return data

df = load_data()

# ----------------------------------
# 4. DASHBOARD HEADER
# ----------------------------------

st.title("📊 Retail Sales Analytics Dashboard")

st.markdown(
    "### Exploratory Data Analysis (EDA) Project"
)

st.caption(
    "SAP ID: 70181075 | Interactive Business Intelligence Dashboard"
)

st.divider()

# ----------------------------------
# 5. SIDEBAR FILTERS
# ----------------------------------

st.sidebar.title("🎛️ Dashboard Filters")

st.sidebar.write("Customize your data analysis.")

# Category filter
categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

# Region filter
regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

# City filter
cities = st.sidebar.multiselect(
    "Select City",
    options=sorted(df["City"].dropna().unique()),
    default=sorted(df["City"].dropna().unique())
)

# Date filters
min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()

st.sidebar.subheader("Date Range")

start_date = st.sidebar.date_input(
    "Start Date",
    value=min_date,
    min_value=min_date,
    max_value=max_date
)

end_date = st.sidebar.date_input(
    "End Date",
    value=max_date,
    min_value=min_date,
    max_value=max_date
)

# ----------------------------------
# 6. FILTER DATA
# ----------------------------------

if start_date > end_date:
    st.error("Start date cannot be after end date.")
    st.stop()

filtered_df = df[
    (df["Category"].isin(categories)) &
    (df["Region"].isin(regions)) &
    (df["City"].isin(cities)) &
    (df["Order_Date"].dt.date >= start_date) &
    (df["Order_Date"].dt.date <= end_date)
].copy()

if filtered_df.empty:
    st.warning("No data found. Please change your filters.")
    st.stop()

# ----------------------------------
# 7. KPI CARDS
# ----------------------------------

st.subheader("📈 Business Performance")

col1, col2, col3, col4 = st.columns(4)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()
average_sales = filtered_df["Sales"].mean()

col1.metric(
    "Total Sales",
    f"Rs. {total_sales:,.0f}"
)

col2.metric(
    "Total Profit",
    f"Rs. {total_profit:,.0f}"
)

col3.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col4.metric(
    "Average Sales",
    f"Rs. {average_sales:,.0f}"
)

st.divider()

# ----------------------------------
# 8. DATASET OVERVIEW
# ----------------------------------

st.subheader("📋 Dataset Overview")

info1, info2, info3 = st.columns(3)

info1.metric("Total Rows", f"{len(filtered_df):,}")
info2.metric("Total Columns", f"{filtered_df.shape[1]}")
info3.metric(
    "Unique Products",
    f"{filtered_df['Product'].nunique()}"
)

with st.expander("View Dataset"):
    st.dataframe(
        filtered_df,
        use_container_width=True
    )

with st.expander("Descriptive Statistics"):
    st.dataframe(
        filtered_df.describe(),
        use_container_width=True
    )

with st.expander("Missing Values Analysis"):
    missing = filtered_df.isnull().sum()
    missing_df = pd.DataFrame({
        "Column": missing.index,
        "Missing Values": missing.values
    })
    st.dataframe(missing_df, use_container_width=True)

st.divider()

# ----------------------------------
# 9. PREPARE CHART DATA
# ----------------------------------

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
)

monthly_sales = (
    filtered_df.assign(
        Month=filtered_df["Order_Date"]
        .dt.to_period("M").dt.to_timestamp()
    )
    .groupby("Month")["Sales"]
    .sum()
)

# ----------------------------------
# 10. PIE CHART
# ----------------------------------

st.subheader("1. Sales Distribution - Pie Chart")

fig, ax = plt.subplots(figsize=(8, 5))

category_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=ax
)

ax.set_ylabel("")
ax.set_title("Sales by Category")

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 11. HISTOGRAM
# ----------------------------------

st.subheader("2. Sales Distribution - Histogram")

fig, ax = plt.subplots(figsize=(9, 5))

sns.histplot(
    data=filtered_df,
    x="Sales",
    bins=30,
    kde=True,
    ax=ax
)

ax.set_title("Distribution of Sales")

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 12. LINE CHART
# ----------------------------------

st.subheader("3. Monthly Sales - Line Chart")

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

ax.set_title("Monthly Sales Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
plt.xticks(rotation=45)

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 13. BAR CHART
# ----------------------------------

st.subheader("4. Category Sales - Bar Chart")

fig, ax = plt.subplots(figsize=(9, 5))

sns.barplot(
    data=filtered_df,
    x="Category",
    y="Sales",
    estimator="sum",
    errorbar=None,
    ax=ax
)

ax.set_title("Total Sales by Category")
plt.xticks(rotation=30)

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 14. SCATTER PLOT
# ----------------------------------

st.subheader("5. Quantity vs Sales - Scatter Plot")

fig, ax = plt.subplots(figsize=(9, 5))

sns.scatterplot(
    data=filtered_df,
    x="Quantity",
    y="Sales",
    hue="Category",
    ax=ax
)

ax.set_title("Relationship Between Quantity and Sales")

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 15. BOX PLOT
# ----------------------------------

st.subheader("6. Sales Distribution - Box Plot")

fig, ax = plt.subplots(figsize=(9, 5))

sns.boxplot(
    data=filtered_df,
    x="Category",
    y="Sales",
    ax=ax
)

ax.set_title("Sales by Category")
plt.xticks(rotation=30)

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 16. HEATMAP
# ----------------------------------

st.subheader("7. Correlation - Heatmap")

fig, ax = plt.subplots(figsize=(10, 7))

correlation = filtered_df.select_dtypes(
    include=np.number
).corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    ax=ax
)

ax.set_title("Correlation Between Numerical Variables")

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 17. AREA CHART
# ----------------------------------

st.subheader("8. Monthly Sales - Area Chart")

fig, ax = plt.subplots(figsize=(10, 5))

ax.fill_between(
    monthly_sales.index,
    monthly_sales.values,
    alpha=0.4
)

ax.plot(
    monthly_sales.index,
    monthly_sales.values
)

ax.set_title("Monthly Sales Area Chart")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
plt.xticks(rotation=45)

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 18. COUNT PLOT
# ----------------------------------

st.subheader("9. Order Count - Count Plot")

fig, ax = plt.subplots(figsize=(9, 5))

sns.countplot(
    data=filtered_df,
    x="Category",
    ax=ax
)

ax.set_title("Number of Orders by Category")
plt.xticks(rotation=30)

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 19. VIOLIN PLOT
# ----------------------------------

st.subheader("10. Sales Distribution - Violin Plot")

fig, ax = plt.subplots(figsize=(9, 5))

sns.violinplot(
    data=filtered_df,
    x="Category",
    y="Sales",
    ax=ax
)

ax.set_title("Sales Distribution by Category")
plt.xticks(rotation=30)

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# ----------------------------------
# 20. FOOTER
# ----------------------------------

st.markdown("""
<div style="text-align:center; padding:20px;">

<h4>Retail Sales Analytics Dashboard</h4>

<p>Exploratory Data Analysis Project</p>

<p>SAP ID: 70181075</p>

<p>Developed using Python, Pandas, NumPy,
Matplotlib, Seaborn and Streamlit</p>

</div>
""", unsafe_allow_html=True)
