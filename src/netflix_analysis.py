import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

if not os.path.exists("../plots"):
    os.makedirs("../plots")

df = pd.read_csv("../data/netflix_titles.csv")

# DATA EXPLORING AND CLEANING
print(f"First 10 Rows: \n{df.head(10)}\n")
print(f"Last 10 rows: \n{df.tail(10)}\n")

print(f"Number of Rows: {df.shape[0]}")
print(f"Number of Columns: {df.shape[1]}\n")

print(df.info())
df["date_added"] = pd.DatetimeIndex(df["date_added"])

print(f"Is There Any Null Values?: \n{df.isnull().sum()}\n")
df.fillna({"country":"Unknown"}, inplace=True)
df["director"].dropna(axis=0)
df["cast"].dropna(axis=0)
df.fillna({"date_added":"Unknown"}, inplace=True)
df.fillna({"rating":"Unknown"}, inplace=True)
df.fillna({"duration":"0"}, inplace=True)
print(f"Is There Any Null Values After Cleaning?: \n{df.isnull().values.any()}\n")

# The top 10 countries with the most films released:
top10_country = df["country"].value_counts().head(10)
print(f"Top 10 Country With The Most Films Released: \n{top10_country}\n")

# Top 5 number of films released per year
top5_film_number_per_year = df["release_year"].value_counts().sort_values(ascending=False).head()
print(f"Top 10 Number Of Films Per Year: \n{top5_film_number_per_year}\n")

# Average film duration
df = df[~df["duration"].str.contains("season", case=False, na=False)]
df["duration"] = df["duration"].str.replace(" min","").astype("int")
average_duration = df["duration"].mean()
print(f"Average Duration: {average_duration}\n")

# The longest movie name
longest_movie = df.sort_values(by='duration', ascending=False).iloc[0]
print(f"The longest movie name: {longest_movie['title']} -{longest_movie['duration']} minutes\n")

# Average duration per movie type
df["movie_types"] = df["listed_in"].str.split(",").str[0]
ave_type = df.groupby("movie_types")["duration"].mean().sort_values(ascending=False)

ave_type.plot(kind="bar", figsize=(12,6), color="red")
plt.title("Average duration per movie type")
plt.xlabel("Movie Types")
plt.ylabel("Average Duration")
plt.xticks(rotation=45)
plt.savefig("plots/avg_duration_by_type.png", dpi=300, bbox_inches="tight")
plt.show()

# The 10 countries with the longest average duration by country
df["unique_country"] = df["country"].str.split(",").str[0]
ave_10country = df.groupby("unique_country")["duration"].mean().sort_values(ascending=False).head(10)

ave_10country.plot(kind="bar", figsize=(12,6), color="skyblue")
plt.title("Average duration per country")
plt.xlabel("Countries")
plt.ylabel("Average Duration")
plt.savefig("plots/avg_duration_by_country.png", dpi=300, bbox_inches="tight")
plt.show()

# Movie type of Dramas number over time
types_inc_dec = df.groupby(["release_year", "movie_types"])["title"].count().reset_index()
drama_trend = types_inc_dec[types_inc_dec["movie_types"] == "Dramas"]

plt.figure(figsize=(13,6))
plt.plot(drama_trend["release_year"],drama_trend["title"], color="green")
plt.title("Number of Drama Movies Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Drama Movies")
plt.grid(True)
plt.savefig("plots/number_of_drama_movies_per_year.png", dpi=300, bbox_inches="tight")
plt.show()

# Only last 5 year's movies
recent_movies = df[df["release_year"] >= (df["release_year"].max()-5)]["release_year"].value_counts()

recent_movies.plot(kind="bar", figsize=(10,5), color="orange")
plt.title("Number of Movies Released Last 5 Year")
plt.xlabel("Year")
plt.ylabel("Number of Movies")
plt.savefig("plots/number_of_movies_last5_years.png", dpi=300, bbox_inches="tight")
plt.show()

# Top 5 most popular directors
popular_directors = df["director"].value_counts().head()

popular_directors.plot(kind="bar", figsize=(8,6), color="pink")
plt.title("Top 5 Most Popular Directors")
plt.xlabel("Director Name")
plt.ylabel("Number of Movie")
plt.savefig("plots/top5_directors.png", dpi=300, bbox_inches="tight")
plt.show()

# Top 5 actors are in the most Netflix movies
popular_actors = df["cast"].str.split(",").explode().str.strip().value_counts().head()

popular_actors.plot(kind="bar", figsize=(8,6), color="purple")
plt.title("Top 5 Most Popular Actors")
plt.xlabel("Actor Name")
plt.ylabel("Number of Movie")
plt.savefig("plots/top5_actors.png", dpi=300, bbox_inches="tight")
plt.show()

# Types Distribution by Decade
df["decade"] = (df["release_year"] // 10) * 10
types_decade_count = df.groupby(["decade", "movie_types"]).size().reset_index(name="count")

plt.figure(figsize=(12,6))
sns.lineplot(data=types_decade_count, x="decade", y="count", hue="movie_types", marker="o")
plt.title("Types Distribution by Decade")
plt.xlabel("Decade")
plt.ylabel("Number of Movie")
plt.legend(title="Type", bbox_to_anchor=(1.05,1), loc="upper left")
plt.savefig("plots/type_dist_by_decade.png", dpi=300, bbox_inches="tight")
plt.show()
