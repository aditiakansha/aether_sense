import pandas as pd

# Load Excel file
df = pd.read_excel("sensor_data.xlsx")

# Show first 5 rows
print(df.head())

# Show column names
print(df.columns)
