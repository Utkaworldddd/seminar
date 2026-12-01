import pandas as pd

df = pd.read_csv('anime-dataset-2023.csv')
df['Score'] = pd.to_numeric(df['Score'], errors='coerce')
df = df[df['Genres'] != 'UNKNOWN'].dropna(subset=['Score'])
df['Genres'] = df['Genres'].str.split(', ')

result = df.explode('Genres').groupby('Genres')['Score'].mean().round(2).sort_values(ascending=False)
print(result)
