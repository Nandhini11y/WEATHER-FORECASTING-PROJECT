
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("===== WEATHER DATA VISUALIZATION =====")

# Load cleaned dataset
df = pd.read_csv("output/cleaned_weather.csv")

# Create graph folder
os.makedirs("graph", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Monthly Average Temperature
monthly_temp = df.groupby("month")["temperature"].mean()

plt.figure(figsize=(10, 5))
plt.plot(monthly_temp.index, monthly_temp.values,
         marker="o", linewidth=2)

plt.title("Monthly Average Temperature")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("graph/monthly_temperature.png")
plt.show()
plt.close()

# 2. City-wise Average Temperature
city_temp = df.groupby("city")["temperature"].mean()

plt.figure(figsize=(9, 5))
city_temp.plot(kind="bar")

plt.title("City-wise Average Temperature")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("graph/city_temperature.png")
plt.show()
plt.close()

# 3. Correlation Heatmap
numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(10, 7))
sns.heatmap(numeric_df.corr(),
            annot=True,
            cmap="coolwarm",
            fmt=".2f")

plt.title("Weather Correlation Heatmap")
plt.tight_layout()
plt.savefig("graph/weather_correlation.png")
plt.show()
plt.close()

# 4. Rainfall Distribution
plt.figure(figsize=(9, 5))
sns.histplot(df["rainfall"], bins=30, kde=True)

plt.title("Rainfall Distribution")
plt.xlabel("Rainfall")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("graph/rainfall_distribution.png")
plt.show()
plt.close()

# 5. Rain Tomorrow Count
rain_count = df["rain_tomorrow"].value_counts().sort_index()

plt.figure(figsize=(7, 5))
rain_count.plot(kind="bar")

plt.title("Rain Tomorrow Prediction Distribution")
plt.xlabel("Rain Tomorrow (0 = No, 1 = Yes)")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("graph/rain_tomorrow.png")
plt.show()
plt.close()

print("\nAll graphs created successfully!")
print("Check the graph folder for saved images.")
