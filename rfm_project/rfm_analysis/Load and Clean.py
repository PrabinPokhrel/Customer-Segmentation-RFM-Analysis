import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_theme(style="whitegrid")

# ── Create output folder properly ─────────
output = r'C:\Users\WELCOME\Desktop\DataAnalysis_Projects\rfm_project\output'
os.makedirs(output, exist_ok=True)

# ── Load data directly from Excel ─────────
df = pd.read_excel(r'C:\Users\WELCOME\Desktop\DataAnalysis_Projects\rfm_project\data\Online_Retail.xlsx')
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
print("✅ Data loaded! Shape:", df.shape)

# ── Clean ─────────────────────────────────
df.dropna(subset=['CustomerID'], inplace=True)
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
df = df[df['Quantity'] > 0]
df = df[df['UnitPrice'] > 0]
df['CustomerID'] = df['CustomerID'].astype(int)
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
print("✅ Cleaned! Shape:", df.shape)

# ── RFM Calculation ───────────────────────
snapshot_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)
print("📅 Snapshot date:", snapshot_date)

rfm = df.groupby('CustomerID').agg(
    Recency   = ('InvoiceDate', lambda x: (snapshot_date - x.max()).days),
    Frequency = ('InvoiceNo',   'nunique'),
    Monetary  = ('TotalPrice',  'sum')
).reset_index()

# ── Score 1–5 ─────────────────────────────
rfm['R_Score'] = pd.qcut(rfm['Recency'], q=5, labels=[5,4,3,2,1]).astype(int)
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), q=5, labels=[1,2,3,4,5]).astype(int)
rfm['M_Score'] = pd.qcut(rfm['Monetary'], q=5, labels=[1,2,3,4,5]).astype(int)
rfm['RFM_Score'] = rfm['R_Score'] + rfm['F_Score'] + rfm['M_Score']
print("✅ RFM scores done!")

# ── Segmentation ──────────────────────────
def assign_segment(row):
    r, f, m = row['R_Score'], row['F_Score'], row['M_Score']
    if r >= 4 and f >= 4 and m >= 4:   return 'VIP'
    elif f >= 4:                         return 'Loyal'
    elif r >= 4 and f <= 2:              return 'New Customer'
    elif r <= 2 and f >= 3:              return 'At Risk'
    elif r <= 2 and f <= 2 and m <= 2:   return 'Lost'
    else:                                return 'Potential'

rfm['Segment'] = rfm.apply(assign_segment, axis=1)
print("\n✅ Segments assigned!")
print(rfm['Segment'].value_counts())

# ── Save CSV for Power BI ─────────────────
rfm.to_csv(os.path.join(output, 'rfm_segments.csv'), index=False, encoding='utf-8-sig')
print("\n✅ rfm_segments.csv saved to output folder!")

# ── Charts ────────────────────────────────
order  = ['VIP','Loyal','Potential','New Customer','At Risk','Lost']
colors = ['#EF9F27','#378ADD','#1D9E75','#9B59B6','#E74C3C','#95A5A6']

# Chart 1 — Segment count
plt.figure(figsize=(8,5))
rfm['Segment'].value_counts().reindex(order, fill_value=0).plot(
    kind='bar', color=colors, edgecolor='white')
plt.title('Customer Count by Segment')
plt.xlabel('Segment'); plt.ylabel('Customers')
plt.xticks(rotation=30); plt.tight_layout()
plt.savefig(os.path.join(output, 'segment_count.png'), dpi=150)
plt.show(); print("✅ Chart 1 saved!")

# Chart 2 — Revenue by segment
plt.figure(figsize=(8,5))
rfm.groupby('Segment')['Monetary'].sum().reindex(order, fill_value=0).plot(
    kind='bar', color=colors, edgecolor='white')
plt.title('Total Revenue by Segment')
plt.xlabel('Segment'); plt.ylabel('Total Revenue (£)')
plt.xticks(rotation=30); plt.tight_layout()
plt.savefig(os.path.join(output, 'segment_revenue.png'), dpi=150)
plt.show(); print("✅ Chart 2 saved!")

# Chart 3 — Fixed RFM Score Distribution
plt.figure(figsize=(8,4))

# Count exact score values instead of histogram bins
rfm['RFM_Score'].value_counts().sort_index().plot(
    kind='bar', color='steelblue', edgecolor='white')

plt.title('RFM Score Distribution')
plt.xlabel('RFM Score (3=lowest → 15=highest)')
plt.ylabel('Number of Customers')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(output, 'rfm_distribution.png'), dpi=150)
plt.show()
print("✅ Chart 3 fixed and saved!")

# Chart 4 — Recency vs Monetary scatter
plt.figure(figsize=(8,5))
colors_map = {'VIP':'#EF9F27','Loyal':'#378ADD','Potential':'#1D9E75',
              'New Customer':'#9B59B6','At Risk':'#E74C3C','Lost':'#95A5A6'}
for segment, group in rfm.groupby('Segment'):
    plt.scatter(group['Recency'], group['Monetary'],
                label=segment, alpha=0.5, s=20,
                color=colors_map.get(segment,'gray'))
plt.title('Recency vs Monetary by Segment')
plt.xlabel('Recency (days)'); plt.ylabel('Total Spend (£)')
plt.legend(); plt.tight_layout()
plt.savefig(os.path.join(output, 'recency_monetary.png'), dpi=150)
plt.show(); print("✅ Chart 4 saved!")

print("\n🎉 All done! Check your output folder.")
