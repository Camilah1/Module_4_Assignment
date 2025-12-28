# Netflix Data Visualization Analysis
# Name: Kamilat Kolawole

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Netflix_shows_movies.csv")

# Data Cleaning
df["director"].fillna("Unknown", inplace=True)
df["cast"].fillna("Unknown", inplace=True)
df["country"].fillna("Unknown", inplace=True)
df["rating"].fillna("Not Rated", inplace=True)
df.dropna(subset=["title", "listed_in"], inplace=True)

# Data Exploration
print("Dataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe(include="all"))

print("\nTop Genres:")
print(df["listed_in"].value_counts().head(10))

print("\nRatings Distribution:")
print(df["rating"].value_counts())

# Data Visualization
top_genres = df["listed_in"].value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_genres.values, y=top_genres.index)
plt.title("Top 10 Most Watched Genres on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 6))
sns.countplot(
    y="rating",
    data=df,
    order=df["rating"].value_counts().index
)
plt.title("Distribution of Netflix Ratings")
plt.xlabel("Count")
plt.ylabel("Rating")
plt.tight_layout()
plt.show()