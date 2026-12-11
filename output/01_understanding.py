
import pandas as pd
import os

# Excel dataset path
file_path = "dataset/weather_data_tamilnadu (1).xlsx"

if os.path.exists(file_path):

    # Read Excel dataset
    df = pd.read_excel(file_path)

    print("\n===== WEATHER DATASET UNDERSTANDING =====")

    # First 5 rows
    print("\n1. First 5 Rows:")
    print(df.head())

    # Dataset size
    print("\n2. Dataset Shape:")
    print(df.shape)

    # Column names
    print("\n3. Column Names:")
    print(df.columns.tolist())

    # Data types
    print("\n4. Data Types:")
    print(df.dtypes)

    # Missing values
    print("\n5. Missing Values:")
    print(df.isnull().sum())

    # Statistical summary
    print("\n6. Statistical Summary:")
    print(df.describe(include="all"))

    print("\nDataset understanding completed successfully!")

else:
    print("Dataset not found! Check the file path.")
