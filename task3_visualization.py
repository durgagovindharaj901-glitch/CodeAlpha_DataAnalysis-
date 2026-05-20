import pandas as pd

data = {
    "Product": ["A", "B", "C", "D", "E"],
    "Sales": [120, 340, 230, 150, 400],
    "Profit": [30, 80, 50, 20, 100]
}

df = pd.DataFrame(data)
print(df)

import matplotlib.pyplot as plt

plt.bar(df["Product"], df["Sales"], color="skyblue")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

import seaborn as sns

sns.scatterplot(x="Sales", y="Profit", data=df, hue="Product", s=100)
plt.title("Sales vs Profit")
plt.show()

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Bar chart
axes[0].bar(df["Product"], df["Sales"], color="lightgreen")
axes[0].set_title("Sales by Product")

# Line chart
axes[1].plot(df["Product"], df["Profit"], marker="o", color="orange")
axes[1].set_title("Profit by Product")

plt.tight_layout()
plt.show()

