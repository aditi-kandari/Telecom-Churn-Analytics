# telecom_churn_analytics.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Title
st.title("📞 Telecom Customer Churn Analytics")

# Upload dataset
uploaded_file = st.file_uploader("Upload Telecom Churn Dataset (CSV)", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # Data Preview
    st.subheader("🔍 Dataset Preview")
    st.write(df.head())

    # Shape
    rows, cols = df.shape
    st.info(f"✅ Dataset loaded with {rows} rows and {cols} columns")

    # Column names
    st.subheader("📋 Columns")
    st.write(df.columns.tolist())

    # Missing values
    st.subheader("🧹 Missing Values")
    st.write(df.isnull().sum())

    # Data Cleaning
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df.dropna(inplace=True)

    # Churn Distribution
    st.subheader("📊 Churn Distribution")
    churn_counts = df['Churn'].value_counts()

    fig, ax = plt.subplots()
    ax.pie(churn_counts, labels=churn_counts.index, autopct='%1.1f%%',
           colors=['#4CAF50', '#F44336'], startangle=140)
    ax.set_title("Churn vs Non-Churn")
    st.pyplot(fig)

    # Churn by Contract
    st.subheader("📉 Churn by Contract Type")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.countplot(data=df, x='Contract', hue='Churn', ax=ax)
    plt.xticks(rotation=20)
    st.pyplot(fig)

    # Monthly Charges vs Churn
    st.subheader("💰 Monthly Charges vs Churn")
    fig, ax = plt.subplots()
    sns.boxplot(data=df, x='Churn', y='MonthlyCharges', ax=ax)
    st.pyplot(fig)

    # Tenure vs Churn
    st.subheader("⏳ Tenure vs Churn")
    fig, ax = plt.subplots()
    sns.histplot(data=df, x='tenure', hue='Churn', bins=30, kde=True, ax=ax)
    st.pyplot(fig)

    # Correlation Heatmap
    st.subheader("🔥 Correlation Heatmap")
    numeric_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']

    corr = df[numeric_cols].corr()
    fig, ax = plt.subplots()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", ax=ax)
    st.pyplot(fig)

    # High Risk Customers
    st.subheader("⚠️ High Risk Customers (Likely to Churn)")

    high_risk = df[
        (df['Contract'] == 'Month-to-month') &
        (df['MonthlyCharges'] > df['MonthlyCharges'].mean()) &
        (df['tenure'] < 12)
    ]

    st.write(high_risk[['customerID', 'MonthlyCharges', 'tenure', 'Contract']].head(10))

    # Insights
    st.subheader("🧠 Key Insights")
    st.markdown("""
    - ⚠️ Customers with **month-to-month contracts** are more likely to churn  
    - 💰 Higher **monthly charges** increase churn probability  
    - ⏳ Customers with **low tenure (< 1 year)** churn more  
    - 🔒 Long-term contracts (1-2 years) reduce churn significantly  
    """)

else:
    st.warning("Please upload your dataset to start analysis.")