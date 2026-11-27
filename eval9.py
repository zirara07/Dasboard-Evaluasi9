
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================
# 1. KONFIGURASI DASHBOARD
# =====================================================
st.set_page_config(
    page_title="Diamond Analytics",
    layout="wide"
)

# =====================================================
# 2. TEMA DAN STYLE DASHBOARD
# =====================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #F4F8FC, #EAF2F8);
    color: #243B53;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #E1EDF7;
}

/* Header */
.header-box {
    background: linear-gradient(120deg, #DCEAF7, #BFD8EE);
    padding: 28px;
    border-radius: 18px;
    text-align: center;
    border: 1px solid #C5DCEE;
    margin-bottom: 20px;
}

.header-box h1 {
    color: #24476B;
    font-size: 36px;
    font-weight: 700;
}

.header-box p {
    color: #5B7895;
    font-size: 15px;
}

/* KPI Cards */
.kpi-card {
    background: #FFFFFF;
    border: 1px solid #D7E6F3;
    padding: 20px;
    border-radius: 16px;
    text-align: center;
    box-shadow: 0 4px 12px rgba(71, 117, 158, 0.08);
}

.kpi-title {
    font-size: 14px;
    color: #6B849B;
    margin-bottom: 8px;
}

.kpi-value {
    font-size: 27px;
    font-weight: 700;
    color: #365F83;
}

/* Section heading */
.section-title {
    color: #365F83;
    font-size: 22px;
    font-weight: 600;
    padding: 8px 0px;
}

/* Buttons */
.stButton>button {
    background-color: #527FA5;
    color: white;
    border: none;
    border-radius: 10px;
}

.stButton>button:hover {
    background-color: #365F83;
    color: white;
}

/* Containers */
[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border-radius: 12px;
    border: 1px solid #D7E6F3;
}

/* Footer */
.footer {
    text-align: center;
    color: #7B94AA;
    padding: 20px;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. LOAD DATASET
# =====================================================
@st.cache_data
def load_data():
    url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/diamonds.csv"
    df = pd.read_csv(url)
    return df

df = load_data()

# Palet warna
warna = [
    "#D3E5F3",
    "#A9CBE3",
    "#7FAED0",
    "#5D8FB5",
    "#456F91",
    "#2D506F"
]

sns.set_theme(style="whitegrid")

# =====================================================
# 4. HEADER DASHBOARD
# =====================================================
st.markdown("""
<div class="header-box">
    <h1>Diamond Analytics</h1>
    <p>Exploring Diamond Quality, Characteristics and Price</p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    "Dashboard interaktif untuk menganalisis harga, kualitas, "
    "karakteristik, dan distribusi berlian berdasarkan dataset Diamonds."
)

# =====================================================
# 5. FILTER DATA
# JUDUL TETAP TERLIHAT, ISI TERSEMBUNYI
# =====================================================
st.sidebar.markdown("## Data Filter")

with st.sidebar.expander("Customize Filter", expanded=False):

    cut_options = sorted(df["cut"].unique())
    color_options = sorted(df["color"].unique())
    clarity_options = sorted(df["clarity"].unique())

    cut_selected = st.multiselect(
        "Diamond Cut",
        options=cut_options,
        default=cut_options
    )

    color_selected = st.multiselect(
        "Diamond Color",
        options=color_options,
        default=color_options
    )

    clarity_selected = st.multiselect(
        "Diamond Clarity",
        options=clarity_options,
        default=clarity_options
    )

    carat_selected = st.slider(
        "Carat Range",
        min_value=float(df["carat"].min()),
        max_value=float(df["carat"].max()),
        value=(float(df["carat"].min()), float(df["carat"].max()))
    )

    price_selected = st.slider(
        "Price Range ($)",
        min_value=int(df["price"].min()),
        max_value=int(df["price"].max()),
        value=(int(df["price"].min()), int(df["price"].max()))
    )

# =====================================================
# 6. FILTERED DATA
# =====================================================
data_filter = df[
    (df["cut"].isin(cut_selected)) &
    (df["color"].isin(color_selected)) &
    (df["clarity"].isin(clarity_selected)) &
    (df["carat"] >= carat_selected[0]) &
    (df["carat"] <= carat_selected[1]) &
    (df["price"] >= price_selected[0]) &
    (df["price"] <= price_selected[1])
].copy()

# =====================================================
# 7. KPI CARDS
# =====================================================
st.markdown(
    '<div class="section-title">Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

total_diamonds = len(data_filter)

avg_price = (
    data_filter["price"].mean()
    if not data_filter.empty else 0
)

avg_carat = (
    data_filter["carat"].mean()
    if not data_filter.empty else 0
)

median_price = (
    data_filter["price"].median()
    if not data_filter.empty else 0
)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Total Diamonds</div>
        <div class="kpi-value">{total_diamonds:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Average Price</div>
        <div class="kpi-value">${avg_price:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Average Carat</div>
        <div class="kpi-value">{avg_carat:.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Median Price</div>
        <div class="kpi-value">${median_price:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# =====================================================
# 8. BOXPLOT
# =====================================================
st.markdown(
    '<div class="section-title">Boxplot Analysis</div>',
    unsafe_allow_html=True
)

if not data_filter.empty:

    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(8, 5))

        sns.boxplot(
            data=data_filter,
            x="cut",
            y="price",
            hue="cut",
            palette=warna,
            legend=False,
            ax=ax
        )

        ax.set_title("Price Distribution by Cut", color="#365F83")
        ax.set_xlabel("Diamond Cut")
        ax.set_ylabel("Price ($)")
        ax.set_facecolor("#FFFFFF")
        fig.patch.set_facecolor("#FFFFFF")

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        fig, ax = plt.subplots(figsize=(8, 5))

        sns.boxplot(
            data=data_filter,
            x="cut",
            y="carat",
            hue="cut",
            palette=warna,
            legend=False,
            ax=ax
        )

        ax.set_title("Carat Distribution by Cut", color="#365F83")
        ax.set_xlabel("Diamond Cut")
        ax.set_ylabel("Carat")
        ax.set_facecolor("#FFFFFF")
        fig.patch.set_facecolor("#FFFFFF")

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

else:
    st.warning("Data tidak tersedia untuk Boxplot.")

# =====================================================
# 9. BARPLOT
# =====================================================
st.markdown(
    '<div class="section-title">Barplot Analysis</div>',
    unsafe_allow_html=True
)

if not data_filter.empty:

    col1, col2 = st.columns(2)

    with col1:
        mean_price = (
            data_filter.groupby("cut", observed=True)["price"]
            .mean()
            .reset_index()
        )

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.barplot(
            data=mean_price,
            x="cut",
            y="price",
            hue="cut",
            palette=warna,
            legend=False,
            ax=ax
        )

        ax.set_title("Average Price by Cut", color="#365F83")
        ax.set_xlabel("Diamond Cut")
        ax.set_ylabel("Average Price ($)")
        fig.patch.set_facecolor("#FFFFFF")

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        count_cut = (
            data_filter["cut"]
            .value_counts()
            .reset_index()
        )

        count_cut.columns = ["cut", "count"]

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.barplot(
            data=count_cut,
            x="cut",
            y="count",
            hue="cut",
            palette=warna,
            legend=False,
            ax=ax
        )

        ax.set_title("Number of Diamonds by Cut", color="#365F83")
        ax.set_xlabel("Diamond Cut")
        ax.set_ylabel("Number of Diamonds")
        fig.patch.set_facecolor("#FFFFFF")

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

else:
    st.warning("Data tidak tersedia untuk Barplot.")

# =====================================================
# 10. PIE CHART
# =====================================================
st.markdown(
    '<div class="section-title">Pie Chart Analysis</div>',
    unsafe_allow_html=True
)

if not data_filter.empty:

    pie_data = data_filter["cut"].value_counts()

    fig, ax = plt.subplots(figsize=(7, 6))

    ax.pie(
        pie_data.values,
        labels=pie_data.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=warna[:len(pie_data)],
        wedgeprops={"edgecolor": "white", "linewidth": 2},
        textprops={"color": "#365F83"}
    )

    ax.set_title("Diamond Cut Proportion", color="#365F83")
    fig.patch.set_facecolor("#FFFFFF")

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

else:
    st.warning("Data tidak tersedia untuk Pie Chart.")

# =====================================================
# 11. HISTOGRAM
# =====================================================
st.markdown(
    '<div class="section-title">Histogram Analysis</div>',
    unsafe_allow_html=True
)

if not data_filter.empty:

    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(8, 5))

        sns.histplot(
            data=data_filter,
            x="price",
            bins=30,
            color="#5D8FB5",
            kde=True,
            ax=ax
        )

        ax.set_title("Price Distribution", color="#365F83")
        ax.set_xlabel("Price ($)")
        ax.set_ylabel("Frequency")
        fig.patch.set_facecolor("#FFFFFF")

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        fig, ax = plt.subplots(figsize=(8, 5))

        sns.histplot(
            data=data_filter,
            x="carat",
            bins=30,
            color="#7FAED0",
            kde=True,
            ax=ax
        )

        ax.set_title("Carat Distribution", color="#365F83")
        ax.set_xlabel("Carat")
        ax.set_ylabel("Frequency")
        fig.patch.set_facecolor("#FFFFFF")

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

else:
    st.warning("Data tidak tersedia untuk Histogram.")

# =====================================================
# 12. HEATMAP
# =====================================================
st.markdown(
    '<div class="section-title">Correlation Heatmap</div>',
    unsafe_allow_html=True
)

if len(data_filter) >= 2:

    numeric_data = data_filter[
        ["carat", "depth", "table", "price", "x", "y", "z"]
    ]

    corr = numeric_data.corr()

    fig, ax = plt.subplots(figsize=(10, 7))

    sns.heatmap(
        corr,
        annot=True,
        cmap="Blues",
        fmt=".2f",
        linewidths=0.5,
        linecolor="white",
        ax=ax
    )

    ax.set_title(
        "Correlation between Numerical Variables",
        color="#365F83"
    )

    fig.patch.set_facecolor("#FFFFFF")

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

else:
    st.warning("Data terlalu sedikit untuk Heatmap.")

# =====================================================
# 13. VIEW DATASET
# =====================================================
st.markdown(
    '<div class="section-title">Dataset View</div>',
    unsafe_allow_html=True
)

with st.expander("View Filtered Dataset"):

    st.dataframe(
        data_filter,
        use_container_width=True
    )

    st.markdown("### Descriptive Statistics")

    st.dataframe(
        data_filter.describe(),
        use_container_width=True
    )

    st.markdown("### Dataset Information")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Number of Rows:", len(data_filter))

    with col2:
        st.write("Number of Columns:", len(data_filter.columns))

# =====================================================
# 14. FOOTER
# =====================================================
st.markdown("""
<div class="footer">
    Diamond Analytics Dashboard | Data Visualization
</div>
""", unsafe_allow_html=True)