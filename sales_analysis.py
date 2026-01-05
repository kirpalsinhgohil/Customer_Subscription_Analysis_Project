import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("customers.csv")

# Convert Subscription Date
df['Subscription Date'] = pd.to_datetime(
    df['Subscription Date'],
    dayfirst=True
)

# Add Year column
df['Year'] = df['Subscription Date'].dt.year

# 1. Customers by Country
country_count = df['Country'].value_counts().head(10)
country_count.plot(kind='bar')
plt.title("Top 10 Countries by Customers")
plt.xlabel("Country")
plt.ylabel("Number of Customers")
plt.show()

# 2. Subscription Trend by Year
yearly_subs = df['Year'].value_counts().sort_index()
yearly_subs.plot(kind='line', marker='o')
plt.title("Customer Subscription Trend by Year")
plt.xlabel("Year")
plt.ylabel("Subscriptions")
plt.show()

print("Analysis completed successfully")
