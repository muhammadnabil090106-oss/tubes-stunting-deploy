import pandas as pd
import numpy as np

print("Generating summary data for charts...")
file_path = "stunting 2021-2024.xlsx"
sheets = ["2021", "2022", "2023", "2024"]
all_data = []

for sheet in sheets:
    df = pd.read_excel(file_path, sheet_name=sheet)
    df["Year"] = sheet
    all_data.append(df)

df_combined = pd.concat(all_data, ignore_index=True)

if df_combined['Z-Score H/A'].dtype == 'object':
    df_combined['Z-Score H/A'] = df_combined['Z-Score H/A'].astype(str).str.replace(',', '.')
df_combined['Z-Score H/A'] = pd.to_numeric(df_combined['Z-Score H/A'], errors='coerce')

df_clean = df_combined.dropna(subset=['Z-Score H/A']).copy()

conditions = [
    (df_clean['Z-Score H/A'] >= -2),
    (df_clean['Z-Score H/A'] >= -3) & (df_clean['Z-Score H/A'] < -2),
    (df_clean['Z-Score H/A'] < -3)
]
choices = [0, 1, 2] # 0=Normal, 1=Stunted, 2=Severely Stunted
df_clean['Severity'] = np.select(conditions, choices, default=0)

summary = df_clean.groupby(['Year', 'Severity']).size().reset_index(name='Jumlah')
summary.to_csv('stunting_summary.csv', index=False)
print("Saved stunting_summary.csv!")
