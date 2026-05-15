import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Credit Risk Dashboard",
    layout="wide"
)

# -----------------------------------
# TITLE
# -----------------------------------

st.title("💳 AI-Powered Credit Risk & Delinquency Analysis Dashboard")

# -----------------------------------
# LOAD DATA
# -----------------------------------

@st.cache_data
def load_data():
    data = pd.read_excel(
        r"D:\Prajakta\PROJECT\Credit-Risk-Dashboard\data\Delinquency_prediction_dataset.xlsx"
    )
    return data

df = load_data()

# -----------------------------------
# DATA CLEANING
# -----------------------------------

# Remove duplicates
df = df.drop_duplicates()

# Fill missing numerical values
numeric_cols = df.select_dtypes(include=np.number).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# Fill missing categorical values
categorical_cols = df.select_dtypes(include="object").columns

for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# -----------------------------------
# SIDEBAR FILTERS
# -----------------------------------

st.sidebar.header("🔍 Filter Data")

if "Employment_Status" in df.columns:

    employment_filter = st.sidebar.multiselect(
        "Select Employment Status",
        options=df["Employment_Status"].unique(),
        default=df["Employment_Status"].unique()
    )

    df = df[df["Employment_Status"].isin(employment_filter)]

# -----------------------------------
# KPI SECTION
# -----------------------------------

st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

total_customers = len(df)

avg_credit_score = round(df["Credit_Score"].mean(), 2)

total_loan = round(df["Loan_Balance"].sum(), 2)

delinquency_rate = round(
    df["Delinquent_Account"].mean() * 100,
    2
)

col1.metric("Total Customers", total_customers)

col2.metric("Average Credit Score", avg_credit_score)

col3.metric(
    "Total Loan Balance",
    f"${total_loan:,.2f}"
)

col4.metric(
    "Delinquency Rate",
    f"{delinquency_rate}%"
)

# -----------------------------------
# CREDIT SCORE DISTRIBUTION
# -----------------------------------

st.subheader("📊 Credit Score Distribution")

fig1 = px.histogram(
    df,
    x="Credit_Score",
    nbins=30,
    title="Credit Score Distribution"
)

st.plotly_chart(fig1, width="stretch")

# -----------------------------------
# INCOME VS LOAN BALANCE
# -----------------------------------

st.subheader("💰 Income vs Loan Balance")

fig2 = px.scatter(
    df,
    x="Income",
    y="Loan_Balance",
    color="Delinquent_Account",
    title="Income vs Loan Balance"
)

st.plotly_chart(fig2, width="stretch")

# -----------------------------------
# DELINQUENCY DISTRIBUTION
# -----------------------------------

st.subheader("⚠️ Delinquency Distribution")

fig3 = px.pie(
    df,
    names="Delinquent_Account",
    title="Delinquent vs Non-Delinquent Customers"
)

st.plotly_chart(fig3, width="stretch")

# -----------------------------------
# MISSED PAYMENTS ANALYSIS
# -----------------------------------

st.subheader("📉 Missed Payments Analysis")

fig4 = px.box(
    df,
    x="Delinquent_Account",
    y="Missed_Payments",
    color="Delinquent_Account",
    title="Missed Payments by Delinquency"
)

st.plotly_chart(fig4, width="stretch")

# -----------------------------------
# CORRELATION HEATMAP
# -----------------------------------

st.subheader("🔥 Correlation Heatmap")

corr = df.corr(numeric_only=True)

fig, ax = plt.subplots(figsize=(12, 8))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    ax=ax
)

st.pyplot(fig)

# -----------------------------------
# RISK SEGMENTATION
# -----------------------------------

st.subheader("🚨 Customer Risk Segmentation")

def risk_category(score):

    if score >= 750:
        return "Low Risk"

    elif score >= 600:
        return "Medium Risk"

    else:
        return "High Risk"

df["Risk_Category"] = df["Credit_Score"].apply(risk_category)

risk_counts = df["Risk_Category"].value_counts()

fig5 = px.bar(
    x=risk_counts.index,
    y=risk_counts.values,
    color=risk_counts.index,
    title="Customer Risk Categories",
    labels={
        "x": "Risk Category",
        "y": "Number of Customers"
    }
)

st.plotly_chart(fig5, width="stretch")

# -----------------------------------
# DATA PREVIEW
# -----------------------------------

st.subheader("📄 Dataset Preview")

st.dataframe(df.head(20), width="stretch")

# -----------------------------------
# FOOTER
# -----------------------------------

st.markdown("---")

st.markdown(
    "Developed using Python, Streamlit, Plotly, Pandas, Matplotlib, and Seaborn"
)