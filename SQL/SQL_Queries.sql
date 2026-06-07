import pandas as pd
import sqlite3

df = pd.read_csv("superstore.csv")

conn = sqlite3.connect("superstore.db")
df.to_sql("superstore", conn, if_exists="replace", index=False)

queries = {
    "Sales by Region": """
        SELECT Region, SUM(Sales) AS Total_Sales
        FROM superstore
        GROUP BY Region
    """,

    "Profit by Category": """
        SELECT Category, SUM(Profit) AS Total_Profit
        FROM superstore
        GROUP BY Category
        ORDER BY Total_Profit DESC
    """,

    "Top 10 Customers": """
        SELECT Customer_Name, SUM(Sales) AS Total_Sales
        FROM superstore
        GROUP BY Customer_Name
        ORDER BY Total_Sales DESC
        LIMIT 10
    """
}

for title, query in queries.items():
    print("\n" + "="*50)
    print(title)
    print("="*50)
    print(pd.read_sql_query(query, conn))

conn.close()


