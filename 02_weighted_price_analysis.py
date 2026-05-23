import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("D:/Petrol Price Prediction/cleaned_petrol_data.csv")

# Make sure columns are float
df['PricePerLiterUSD'] = df['PricePerLiterUSD'].astype(float)
df['ConsumptionSharePercent'] = df['ConsumptionSharePercent'].astype(float)

# 🎯 Calculate Weighted Average Petrol Price
weighted_avg_price = (df['PricePerLiterUSD'] * df['ConsumptionSharePercent']).sum() / df['ConsumptionSharePercent'].sum()

print(f"\n🟢 Weighted Average Petrol Price Per Liter (USD): ${weighted_avg_price:.2f}")

# 🔢 Show top 10 highest price countries
top10 = df.sort_values(by='PricePerLiterUSD', ascending=False).head(10)

# 📊 Bar Chart of Top 10 Countries by Petrol Price
plt.figure(figsize=(10, 6))
plt.bar(top10['Country'], top10['PricePerLiterUSD'], color='tomato')
plt.axhline(y=weighted_avg_price, color='blue', linestyle='--', label=f'Weighted Avg = ${weighted_avg_price:.2f}')
plt.xlabel('Country')
plt.ylabel('Petrol Price Per Liter (USD)')
plt.title('Top 10 Countries by Petrol Price Per Liter (USD)')
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()
