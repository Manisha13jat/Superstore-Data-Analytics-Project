import pandas as pd
from pathlib import Path

csv_path = Path('Dataset') / 'Sample - Superstore.csv'
if not csv_path.exists():
    raise FileNotFoundError(f"Dataset file not found: {csv_path.resolve()}")

try:
    df = pd.read_csv(csv_path, encoding='utf-8', parse_dates=['Order Date', 'Ship Date'])
except Exception:
    df = pd.read_csv(csv_path, encoding='cp1252', parse_dates=['Order Date', 'Ship Date'])

# Query 1: Sales by Region
q1 = df.groupby('Region', dropna=False)['Sales'].sum().reset_index().rename(columns={'Sales': 'Total_Sales'})
# Query 2: Profit by Category
q2 = df.groupby('Category', dropna=False)['Profit'].sum().reset_index().rename(columns={'Profit': 'Total_Profit'}).sort_values('Total_Profit', ascending=False)
# Query 3: Top 10 Customers by Sales
q3 = df.groupby('Customer Name', dropna=False)['Sales'].sum().reset_index().rename(columns={'Sales': 'Total_Sales'}).sort_values('Total_Sales', ascending=False).head(10)
# Query 4: Monthly Sales Trend by Order Date
q4 = df.groupby('Order Date', dropna=False)['Sales'].sum().reset_index().rename(columns={'Sales': 'Total_Sales'}).sort_values('Order Date')
# Query 5: KPI Summary
q5 = pd.DataFrame([{
    'Total_Sales': df['Sales'].sum(),
    'Total_Profit': df['Profit'].sum(),
    'Total_Quantity': df['Quantity'].sum(),
    'Average_Sales': df['Sales'].mean()
}])

output_dir = Path('Dataset')
output_dir.mkdir(parents=True, exist_ok=True)

q1.to_csv(output_dir / 'sales_by_region.csv', index=False)
q2.to_csv(output_dir / 'profit_by_category.csv', index=False)
q3.to_csv(output_dir / 'top_10_customers.csv', index=False)
q4.to_csv(output_dir / 'monthly_sales_trend.csv', index=False)
q5.to_csv(output_dir / 'kpi_summary.csv', index=False)

print('Exported CSV files to Dataset/')
print('Files:')
print(' - sales_by_region.csv')
print(' - profit_by_category.csv')
print(' - top_10_customers.csv')
print(' - monthly_sales_trend.csv')
print(' - kpi_summary.csv')
