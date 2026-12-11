
import pandas as pd
import os

print("===== WEATHER DATA CLEANING =====")

# Load original Excel dataset
file_path = "dataset/weather_data_tamilnadu (1).xlsx"

df = pd.read_excel(file_path)

print("\nOriginal Dataset Shape:")
print(df.shape)

# Step 1: Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Step 2: Remove duplicate records
df = df.drop_duplicates()

print("\nDuplicate Records Removed.")

# Step 3: Handle missing numerical values
for col in df.select_dtypes(include="number").columns:

    if df[col].isnull().any():

        median_value = df[col].median()

        if pd.notna(median_value):
            df[col] = df[col].fillna(median_value)

# Step 4: Handle missing categorical values
for col in df.select_dtypes(include=["object", "category"]).columns:

    if df[col].isnull().any():

        mode_value = df[col].mode()

        if not mode_value.empty:
            df[col] = df[col].fillna(mode_value[0])
        else:
            df[col] = df[col].fillna("Unknown")

# Step 5: Create output folder
os.makedirs("output", exist_ok=True)

# Step 6: Save cleaned dataset
output_path = "output/cleaned_weather.csv"

df.to_csv(output_path, index=False)

# Step 7: Display final results
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nFirst 5 Cleaned Records:")
print(df.head())

print("\nData Cleaning Completed Successfully!")
print("Cleaned dataset saved at:", output_path)
