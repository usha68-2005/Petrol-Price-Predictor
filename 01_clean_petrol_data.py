import pandas as pd

# Load dataset
df = pd.read_csv('D:/Petrol Price Prediction/Petrol Dataset June 23 2022 -- Version 2.csv', encoding='latin1')

print("Actual column names:\n", df.columns.tolist(), "\n")

# Drop unnecessary columns
df = df.drop(columns=[col for col in df.columns if 'Unnamed' in col or col == 'S#'], errors='ignore')

# Rename columns
df.rename(columns={
    'Country': 'Country',
    'Price Per Liter (USD)': 'PricePerLiterUSD',
    'World Share': 'ConsumptionSharePercent'
}, inplace=True)

# Drop rows with missing values in these key columns
df = df.dropna(subset=['PricePerLiterUSD', 'ConsumptionSharePercent'])

# Clean and convert 'ConsumptionSharePercent' from strings like '20%' to float
df['ConsumptionSharePercent'] = df['ConsumptionSharePercent'].str.replace('%', '').str.strip()
df['ConsumptionSharePercent'] = df['ConsumptionSharePercent'].astype(float)

# Convert price to float (just to be sure)
df['PricePerLiterUSD'] = df['PricePerLiterUSD'].astype(float)

# Preview
print("Cleaned Data Preview:\n", df.head())

# Save
df.to_csv("cleaned_petrol_data.csv", index=False)
print("\n✅ Cleaned data saved to 'cleaned_petrol_data.csv'")
