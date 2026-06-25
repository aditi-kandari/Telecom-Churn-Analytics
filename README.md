# 📞 Telecom Customer Churn Analytics

A **Streamlit-based data analytics dashboard** that helps analyze customer churn in the telecom industry. The application enables users to upload a telecom customer dataset, perform exploratory data analysis (EDA), visualize customer behavior, and identify customers who are at a higher risk of churning.

---

## 🚀 Features

* 📂 Upload Telecom Customer Churn dataset (CSV)
* 🔍 Preview the uploaded dataset
* 📋 Display dataset information and column names
* 🧹 Detect and remove missing values
* 📊 Churn distribution visualization
* 📉 Churn analysis based on contract type
* 💰 Monthly charges vs churn analysis
* ⏳ Tenure vs churn visualization
* 🔥 Correlation heatmap for numerical features
* ⚠️ Identify high-risk customers
* 🧠 Business insights generated from the analysis

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Programming Language:** Python
* **Libraries:**

  * Pandas
  * Matplotlib
  * Seaborn

---

## 📁 Project Structure

```
Telecom-Churn-Analytics/
│── telecom_churn_analytics.py
│── telecom_churn.csv
│── requirements.txt
│── README.md
```

---

## 📊 Dashboard Modules

### Dataset Overview

* Preview uploaded dataset
* Display dataset dimensions
* List all available columns
* Check missing values

### Data Cleaning

* Convert `TotalCharges` to numeric format
* Remove missing records

### Data Visualization

* Churn Distribution (Pie Chart)
* Contract Type vs Churn
* Monthly Charges vs Churn
* Tenure Distribution
* Correlation Heatmap

### High-Risk Customer Identification

Customers are marked as high risk if they:

* Have a **Month-to-Month** contract
* Pay **above-average monthly charges**
* Have a **tenure of less than 12 months**

---

## 📈 Business Insights

* Customers with **Month-to-Month contracts** have the highest churn rate.
* Higher **Monthly Charges** are associated with increased customer churn.
* Customers with **short tenure** are more likely to leave the service.
* Long-term contracts significantly improve customer retention.

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/aditi-kandari/Telecom-Churn-Analytics.git
```

Move into the project directory

```bash
cd Telecom-Churn-Analytics
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run telecom_churn_analytics.py
```

---

## 📂 Dataset

This project uses the **IBM Telecom Customer Churn Dataset**, which contains customer demographic information, service subscriptions, billing details, and churn status.

---

## 🎯 Future Enhancements

* 🤖 Machine Learning model for churn prediction
* 📊 Interactive charts using Plotly
* 🎛️ Dashboard filters and search options
* 📥 Export reports to CSV/PDF
* 🌐 Deploy using Streamlit Community Cloud
* 📈 KPI cards and business metrics

---

## 👩‍💻 Author

**Aditi Kandari**

B.Tech Computer Science & Design
GL Bajaj Institute of Technology and Management

---

### ⭐ If you found this project useful, consider giving it a star on GitHub!
