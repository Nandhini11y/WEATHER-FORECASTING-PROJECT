
import pandas as pd

print("===== EXPLORATORY DATA ANALYSIS =====")

# Load cleaned dataset
df = pd.read_csv("output/cleaned_weather.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# 1. Dataset information
print("\n1. Dataset Information:")
print(df.info())

# 2. Statistical summary
print("\n2. Statistical Summary:")
print(df.describe())

# 3. City-wise average temperature
print("\n3. City-wise Average Temperature:")
print(df.groupby("city")["temperature"].mean())

# 4. City-wise average rainfall
print("\n4. City-wise Average Rainfall:")
print(df.groupby("city")["rainfall"].mean())

# 5. Average humidity
print("\n5. Average Humidity:")
print(df["humidity"].mean())

# 6. Maximum and minimum temperature
print("\n6. Maximum Temperature:")
print(df["temperature"].max())

print("\nMinimum Temperature:")
print(df["temperature"].min())

# 7. Rain tomorrow distribution
print("\n7. Rain Tomorrow Distribution:")
print(df["rain_tomorrow"].value_counts())

# 8. Monthly average temperature
print("\n8. Monthly Average Temperature:")
print(df.groupby("month")["temperature"].mean())

# 9. Correlation
print("\n9. Weather Correlation:")
print(df.select_dtypes(include="number").corr())

print("\nEDA Completed Successfully!")
