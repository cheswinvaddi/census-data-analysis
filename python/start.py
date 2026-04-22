import pandas as pd

# Load dataset
df = pd.read_csv("C:/Users/chesw/Downloads/6. India Census 2011.csv")

# Basic checks
print("Missing values:\n", df.isnull().sum())
print("\nDuplicates:", df.duplicated().sum())
print("\nSummary:\n", df.describe())

# Clean text
df['State_name'] = df['State_name'].str.title()
df['District_name'] = df['District_name'].str.title()

# Feature engineering
df['Literacy_Rate'] = (df['Literate'] / df['Population']) * 100
df['Sex_Ratio'] = (df['Female'] / df['Male']) * 1000
df['Work_Rate'] = (df['Workers'] / df['Population']) * 100

# Analysis
print("\nTop 10 districts by literacy:")
print(df.sort_values(by='Literacy_Rate', ascending=False).head(10))

print("\nState-wise population:")
print(df.groupby('State_name')['Population'].sum().sort_values(ascending=False))

print("\nAverage literacy per state:")
print(df.groupby('State_name')['Literacy_Rate'].mean())

# 🔥 Select only required columns (IMPORTANT)
df_clean = df[['State_name', 'District_name', 'Population', 'Male', 'Female', 'Literate', 'Workers']]

# 🔥 Save cleaned dataset
df_clean.to_csv("C:/data/clean_census.csv", index=False)

print("Cleaned file saved successfully!")