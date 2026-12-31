
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="VerdantVista | EDA Dashboard",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# COLOR THEME
# ----------------------------------

BG = "#0B211A"
CARD = "#15372B"
GREEN = "#1D4937"
GOLD = "#D4AF37"
WHITE = "#F5F5F0"
MUTED = "#B8C8BE"

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown(f"""
<style>

.stApp {{
    background-color: {BG};
    color: {WHITE};
}}

header[data-testid="stHeader"] {{
    background-color: {BG};
}}

section[data-testid="stSidebar"] {{
    background-color: #102C22;
    border-right: 1px solid {GOLD};
}}

h1, h2, h3 {{
    color: {GOLD} !important;
}}

p, label, span {{
    color: {WHITE};
}}

div[data-testid="stMetric"] {{
    background: {CARD};
    border: 1px solid #28513C;
    border-radius: 14px;
    padding: 18px;
    transition: 0.3s ease;
}}

div[data-testid="stMetric"]:hover {{
    border: 2px solid {GOLD};
    box-shadow: 0 0 12px #D4AF3755;
}}

div[data-testid="stVerticalBlockBorderWrapper"] {{
    border: 1px solid #28513C;
    border-radius: 14px;
    transition: 0.3s ease;
}}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {{
    border: 2px solid {GOLD};
}}

.stButton button {{
    background-color: {GREEN};
    color: {WHITE};
    border: 1px solid {GOLD};
    border-radius: 10px;
}}

.stButton button:hover {{
    background-color: {GOLD};
    color: #102C22;
    border: 2px solid {GOLD};
}}

[data-testid="stSelectbox"] > div:hover,
[data-testid="stMultiSelect"] > div:hover,
[data-testid="stTextInput"] > div:hover {{
    border-color: {GOLD};
}}

hr {{
    border-color: #42624D;
}}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
/* Poori website */
.stApp, [data-testid="stHeader"] {
    background-color: #03150F !important;
}
[data-testid="stSidebar"] {
    background-color: #062219 !important;
}

/* Cards: bottle green */
[data-testid="stMetric"] {
    background: #006A4E !important;
    border: 2px solid transparent !important;
    border-radius: 14px;
    padding: 18px;
    transition: 0.3s;
}
[data-testid="stMetric"]:hover {
    border-color: #FFD700 !important;
    box-shadow: 0 0 14px #FFD70080;
}

/* Card ka heading */
[data-testid="stMetricLabel"] * {
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

/* Card ki value */
[data-testid="stMetricValue"], [data-testid="stMetricValue"] * {
    color: #FFD700 !important;
    font-family: 'Segoe UI', sans-serif !important;
    font-size: 24px !important;
    white-space: normal !important;
    overflow: visible !important;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# HEADER
# ----------------------------------

st.markdown("""
<h1 style="text-align:center; color:#D4AF37;">
    🌿 VerdantVista
</h1>

<p style="text-align:center; color:#B8C8BE;">
    Explore • Analyze • Discover
</p>
""", unsafe_allow_html=True)

st.divider()

# ----------------------------------
# DATASET UPLOAD
# ----------------------------------

st.sidebar.title("Dashboard Controls")

uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV Dataset",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    st.info("Please upload your CSV dataset to explore the dashboard.")
    st.stop()

# ----------------------------------
# DATA OVERVIEW
# ----------------------------------

st.header("📊 Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Rows", f"{df.shape[0]:,}")

with col2:
    st.metric("Total Columns", df.shape[1])

with col3:
    st.metric("Missing Values", int(df.isnull().sum().sum()))

with col4:
    st.metric("Duplicate Rows", int(df.duplicated().sum()))

st.divider()

# ----------------------------------
# DATA PREVIEW
# ----------------------------------

st.header("Dataset Preview")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

# ----------------------------------
# DATA SUMMARY
# ----------------------------------

st.header("Statistical Summary")

st.dataframe(
    df.describe(include="all").fillna("N/A"),
    use_container_width=True
)

# ----------------------------------
# COLUMN SELECTION
# ----------------------------------

st.sidebar.header("Chart Settings")

numeric_columns = df.select_dtypes(
    include="number"
).columns.tolist()

all_columns = df.columns.tolist()

if numeric_columns:
    selected_column = st.sidebar.selectbox(
        "Select Numeric Column",
        numeric_columns
    )

    # ----------------------------------
    # HISTOGRAM
    # ----------------------------------

    st.header("Data Distribution")

    fig = px.histogram(
        df,
        x=selected_column,
        title=f"Distribution of {selected_column}",
        color_discrete_sequence=[GOLD]
    )

    fig.update_layout(
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font_color=WHITE
    )

    st.plotly_chart(fig, use_container_width=True)

    # ----------------------------------
    # BOX PLOT
    # ----------------------------------

    st.header("Box Plot")

    fig2 = px.box(
        df,
        y=selected_column,
        title=f"Box Plot - {selected_column}",
        color_discrete_sequence=[GOLD]
    )

    fig2.update_layout(
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font_color=WHITE
    )

    st.plotly_chart(fig2, use_container_width=True)

    # ----------------------------------
    # CORRELATION HEATMAP
    # ----------------------------------

    if len(numeric_columns) > 1:

        st.header("Correlation Heatmap")

        corr = df[numeric_columns].corr()

        fig3 = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale=[
                "#0B211A",
                "#1D4937",
                "#D4AF37"
            ],
            title="Feature Correlation"
        )

        fig3.update_layout(
            paper_bgcolor=CARD,
            font_color=WHITE
        )

        st.plotly_chart(fig3, use_container_width=True)

else:
    st.warning("No numeric columns found in the uploaded dataset.")

# ----------------------------------
# CATEGORICAL ANALYSIS
# ----------------------------------

categorical_columns = df.select_dtypes(
    include=["object", "category"]
).columns.tolist()

if categorical_columns:

    st.header("Categorical Analysis")

    category = st.selectbox(
        "Select Category",
        categorical_columns
    )

    counts = df[category].value_counts().head(15)

    fig4 = px.bar(
        x=counts.index.astype(str),
        y=counts.values,
        title=f"Top Categories - {category}",
        color_discrete_sequence=[GOLD]
    )

    fig4.update_layout(
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font_color=WHITE,
        xaxis_title=category,
        yaxis_title="Count"
    )

    st.plotly_chart(fig4, use_container_width=True)

# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.markdown("""
<p style="text-align:center; color:#D4AF37;">
    VerdantVista | EDA & Data Analytics Dashboard
</p>
<p style="text-align:center; color:#B8C8BE;">
    Designed with Python and Streamlit
</p>
""", unsafe_allow_html=True)
