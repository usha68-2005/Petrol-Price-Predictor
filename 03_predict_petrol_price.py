import pandas as pd

df = pd.read_csv('cleaned_petrol_data.csv')
print("Actual column names:")
print(df.columns.tolist())
