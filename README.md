# 🛍️ Customer Segmentation - RFM Analysis

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat&logo=python)
![Power BI](https://img.shields.io/badge/PowerBI-Dashboard-yellow?style=flat&logo=powerbi)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=flat)

> End-to-end customer segmentation project using RFM (Recency, Frequency, Monetary) analysis to identify VIP, Loyal, At-Risk and Lost customers from 541,909 retail transactions.

---

## 📋 Table of Contents
- [Project Overview](#-project-overview)
- [Dataset](#-dataset)
- [Project Structure](#-project-structure)
- [Tools & Technologies](#-tools--technologies)
- [What is RFM?](#-what-is-rfm)
- [Analysis Steps](#-analysis-steps)
- [Key Findings](#-key-findings)
- [Business Recommendations](#-business-recommendations)
- [Dashboard Preview](#-dashboard-preview)
- [How to Run](#-how-to-run)

---

## 📌 Project Overview

Not all customers are equal. This project segments 4,338 customers into meaningful groups using RFM scoring so marketing teams can:

- Retain VIP customers who generate the most revenue
- Re-engage at-risk customers before they leave
- Nurture potential customers into loyal buyers
- Stop wasting budget on lost customers

---

## 📊 Dataset

| Property | Details |
|---|---|
| **Name** | Online Retail Dataset |
| **Source** | [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/Online+Retail) |
| **Transactions** | 541,909 |
| **Customers** | 4,338 (after cleaning) |
| **Period** | Dec 2010 – Dec 2011 |
| **Country** | UK-based online retail store |

---

## 📁 Project Structure
```
rfm_project/
│
├── data/
│   └── Online_Retail.xlsx
│
├── output/
│   ├── rfm_segments.csv
│   ├── segment_count.png
│   ├── segment_revenue.png
│   ├── rfm_distribution.png
│   └── recency_monetary.png
│
├── PowerBI/
│   └── RFM_Dashboard.pbix
│
├── rfm_analysis
└── Screenshots
    └── dashboard
```

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| **Python** | Data cleaning, RFM calculation, segmentation |
| **pandas** | Data manipulation |
| **matplotlib / seaborn** | Visualisations |
| **Power BI** | Interactive dashboard |

---

## 🧠 What is RFM?

| Letter | Meaning | Question |
|---|---|---|
| **R** — Recency | Days since last purchase | How recently did they buy? |
| **F** — Frequency | Number of orders | How often do they buy? |
| **M** — Monetary | Total amount spent | How much have they spent? |

Each customer gets a score of **1–5** for each metric. Scores are combined to place customers into segments.

---

## 🔄 Analysis Steps

### Step 1 — Data Cleaning
- Removed 135,080 rows with missing CustomerID
- Removed cancelled orders (InvoiceNo starting with C)
- Removed negative quantities and zero prices
- Created TotalPrice = Quantity × UnitPrice
- Result: **397,884 clean transactions**

### Step 2 — RFM Calculation
- Snapshot date set to 1 day after last transaction
- Calculated Recency, Frequency, Monetary per customer
- Scored each metric 1–5 using quintiles
- Combined into RFM Score (3 = lowest, 15 = highest)

### Step 3 — Segmentation Rules

| Segment | Rule |
|---|---|
| VIP | R≥4 and F≥4 and M≥4 |
| Loyal | F≥4 |
| New Customer | R≥4 and F≤2 |
| At Risk | R≤2 and F≥3 |
| Lost | R≤2 and F≤2 and M≤2 |
| Potential | All others |

---

## 🔍 Key Findings

| Segment | Customers | Total Revenue | Avg Recency | Avg Frequency |
|---|---|---|---|---|
| VIP | 963 | £5.8M | 12.86 days | 11.08 orders |
| Loyal | 773 | £1.3M | 73.38 days | 5.03 orders |
| Potential | 1,090 | £1.05M | 71.02 days | 1.73 orders |
| Lost | 826 | £0.2M | 228.50 days | 1.04 orders |
| At Risk | 368 | £0.4M | 164.63 days | 2.29 orders |
| New Customer | 314 | £0.1M | 18.52 days | 1.24 orders |

**Key insight:** VIP customers are only 22% of total customers but generate **65% of total revenue**.

---

## 💡 Business Recommendations

### 👑 VIP Customers
- ✅ Launch exclusive loyalty rewards program
- ✅ Offer early access to new products
- ✅ Assign dedicated account managers

### 💙 Loyal Customers
- ✅ Upsell higher-value products
- ✅ Offer bundle deals to increase spend
- ✅ Send personalised thank-you emails

### 🌱 Potential Customers
- ✅ Send targeted offers after first purchase
- ✅ Onboarding email sequence to educate about products
- ✅ Discount on second purchase to build habit

### ⚠️ At Risk Customers
- ✅ Send win-back campaign immediately
- ✅ Offer time-limited discount (e.g. 20% off, valid 7 days)
- ✅ Survey them to understand why they stopped buying

### 💔 Lost Customers
- ✅ Final re-engagement email with strong offer
- ✅ If no response, remove from active marketing budget
- ✅ Analyse common traits to prevent future churn

---

## 📊 Dashboard Preview

### RFM Customer Segmentation Dashboard
![Dashboard](https://github.com/PrabinPokhrel/Customer-Segmentation-RFM-Analysis/blob/main/rfm_project/Screenshots/dashboard.png)

---

## ▶️ How to Run

### 1. Clone the repository
```
git clone https://github.com/YOUR_USERNAME/customer-segmentation-rfm.git
cd customer-segmentation-rfm
```

### 2. Install libraries
```
pip install pandas numpy matplotlib seaborn openpyxl
```

### 3. Download dataset
- Go to https://archive.ics.uci.edu/ml/datasets/Online+Retail
- Download Online_Retail.xlsx
- Place inside data/ folder

### 4. Run analysis
```
python rfm_analysis.py
```

### 5. View dashboard
- Open PowerBI/RFM_Dashboard.pbix in Power BI Desktop

---

## 👤 Author

**Prabin Pokhrel**
Master's in Business Intelligence — Dalarna University
- GitHub: [@PrabinPokhrel](https://github.com/PrabinPokhrel)

---

*⭐ If you found this project helpful, please give it a star!*
