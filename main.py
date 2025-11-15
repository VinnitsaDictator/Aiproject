import pandas as pd


data = [
    {"Customer": "Ivan", "Category": "Electronics", "OrderDate": "2023-06-03", "Quantity": 2, "Price": 300},
    {"Customer": "Anna", "Category": "Books", "OrderDate": "2023-06-05", "Quantity": 4, "Price": 120},
    {"Customer": "Oleh", "Category": "Clothes", "OrderDate": "2023-06-07", "Quantity": 5, "Price": 75},
    {"Customer": "Daria", "Category": "Electronics", "OrderDate": "2023-06-09", "Quantity": 1, "Price": 550},
    {"Customer": "Ivan", "Category": "Books", "OrderDate": "2023-06-12", "Quantity": 2, "Price": 130},
    {"Customer": "Anna", "Category": "Clothes", "OrderDate": "2023-06-10", "Quantity": 6, "Price": 80},
]


df = pd.DataFrame(data)


df['OrderDate'] = pd.to_datetime(df['OrderDate'])


df['TotalAmount'] = df['Quantity'] * df['Price']

print('\n=== Full DataFrame ===')
print(df)


total_revenue = df['TotalAmount'].sum()
average_amount = df['TotalAmount'].mean()
orders_per_customer = df.groupby('Customer').size()

print('\n=== Metrics ===')
print(f'Total revenue: {total_revenue}')
print(f'Average order TotalAmount: {average_amount}')
print('\nNumber of orders per customer:')
print(orders_per_customer)


big_orders = df[df['TotalAmount'] > 500]
print('\n=== Orders with TotalAmount > 500 ===')
print(big_orders)


df_sorted = df.sort_values('OrderDate', ascending=False)
print('\n=== DataFrame sorted by OrderDate (desc) ===')
print(df_sorted)


start = pd.to_datetime('2023-06-05')
end = pd.to_datetime('2023-06-10')
mask = (df['OrderDate'] >= start) & (df['OrderDate'] <= end)
period_orders = df[mask]
print(f"\n=== Orders between {start.date()} and {end.date()} (inclusive) ===")
print(period_orders)


grouped = df.groupby('Category').agg({'Quantity': 'sum', 'TotalAmount': 'sum'})
grouped = grouped.rename(columns={'Quantity': 'TotalItems', 'TotalAmount': 'TotalSales'})
print('\n=== Aggregation by Category ===')
print(grouped)


top_customers = df.groupby('Customer')['TotalAmount'].sum().sort_values(ascending=False).head(3)
print('\n=== TOP-3 customers by total purchases ===')
print(top_customers)


if __name__ == '__main__':
    pass
