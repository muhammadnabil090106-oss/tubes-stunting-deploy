import pandas as pd
import numpy as np
import datetime
from sklearn.model_selection import train_test_split
from imblearn.over_sampling import SMOTE
from sklearn.ensemble import RandomForestClassifier
import pickle
import warnings
warnings.filterwarnings('ignore')

print("Loading data...")
file_path = "stunting 2021-2024.xlsx"
sheets = ["2021", "2022", "2023", "2024"]
all_data = []
for sheet in sheets:
    df = pd.read_excel(file_path, sheet_name=sheet)
    df["Year"] = sheet
    all_data.append(df)

df_combined = pd.concat(all_data, ignore_index=True)

print("Preprocessing...")
def parse_weight(val):
    if isinstance(val, datetime.datetime):
        return float(f"{val.day}.{val.month}")
    return val

df_combined['Weight'] = df_combined['Weight'].apply(parse_weight)
df_combined['Weight'] = pd.to_numeric(df_combined['Weight'], errors='coerce')

if df_combined['Z-Score H/A'].dtype == 'object':
    df_combined['Z-Score H/A'] = df_combined['Z-Score H/A'].astype(str).str.replace(',', '.')
df_combined['Z-Score H/A'] = pd.to_numeric(df_combined['Z-Score H/A'], errors='coerce')

df_combined.loc[df_combined['Weight'] > 100, 'Weight'] = df_combined.loc[df_combined['Weight'] > 100, 'Weight'] / 1000

df_clean = df_combined.dropna(subset=['Age (Month)', 'Weight', 'Height', 'Gender', 'Z-Score H/A']).copy()
df_clean['Gender'] = df_clean['Gender'].replace({'L': 'M', 'P': 'F'})

df_mc = df_clean.copy()
conditions = [
    (df_mc['Z-Score H/A'] >= -2),
    (df_mc['Z-Score H/A'] >= -3) & (df_mc['Z-Score H/A'] < -2),
    (df_mc['Z-Score H/A'] < -3)
]
choices = [0, 1, 2] # 0=Normal, 1=Stunted, 2=Severely Stunted
df_mc['Severity'] = np.select(conditions, choices, default=0)

df_mc = df_mc[['Age (Month)', 'Weight', 'Height', 'Gender', 'Severity']]
df_mc = pd.get_dummies(df_mc, columns=['Gender'], drop_first=True)

for col in ['Age (Month)', 'Weight', 'Height']:
    Q1 = df_mc[col].quantile(0.25)
    Q3 = df_mc[col].quantile(0.75)
    IQR = Q3 - Q1
    df_mc = df_mc[(df_mc[col] >= Q1 - 1.5 * IQR) & (df_mc[col] <= Q3 + 1.5 * IQR)]

print("Splitting data...")
X = df_mc.drop('Severity', axis=1)
y = df_mc['Severity']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print("Applying SMOTE...")
smote = SMOTE(random_state=42)
X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)

print("Training model...")
rf_model = RandomForestClassifier(random_state=42)
rf_model.fit(X_train_smote, y_train_smote)

print("Saving model to model_stunting.pkl...")
with open("model_stunting.pkl", "wb") as f:
    pickle.dump(rf_model, f)

print("Done!")
