import pandas as pd

df = pd.read_csv("netflix_titles.csv")

df['date_added'] = pd.to_datetime(df['date_added'])
df['release_year'] = df['release_year'].astype(int)


df['content_age'] = 2025 - df['release_year']


df.fillna("Unknown", inplace=True)


type_count = df['type'].value_counts()
print(type_count)


growth = df.groupby('release_year').size()
print(growth)


country_count = df['country'].value_counts().head(10)
print(country_count)


genres = df['listed_in'].str.split(", ").explode().value_counts().head(10)
print(genres)


ratings = df['rating'].value_counts()
print(ratings)


directors = df['director'].value_counts().head(10)
print(directors)
