import logging as lg
import pandas as pd
import matplotlib.pyplot as plt


lg.basicConfig(
                filename="outputs/log.log",
                level=lg.INFO,
                format="%(asctime)s - %(levelname)s - %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
                )


df = pd.read_csv("data/netflix1_raw.csv", na_values="Not Given")

lg.info("Columns and rows:%s", df.shape)
lg.info("Cleaning started")

missing_values_i = df.isnull().sum()
missing_values_i_sum = missing_values_i.sum()

lg.info("Initially missing:\n%s", missing_values_i)
print(f"Initially missing:\n{missing_values_i}")

df.drop_duplicates(["title", "director", "release_year", "rating", "duration"])
df["country"] = df["country"].fillna(df["country"].mode()[0])
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

missing_values_f = df.isnull().sum()
missing_values_f_sum = missing_values_f.sum()

lg.info("Finally missing:%s", missing_values_f)
print(f"Finally missing:\n{missing_values_f}")

if missing_values_f_sum > 1 :
    lg.warning("Missing values after cleaning:%d", missing_values_f_sum)

df.to_csv("data/netflix1_cleaned.csv", index=False)
lg.info("Cleaning done.")

lg.info("Analysis and visualization started.")

content_type = df.groupby("type")["show_id"].count()
plt.bar(content_type.index, content_type.values)
plt.xlabel("Content type")
plt.savefig("outputs/content_type.png")
plt.show()

df["year"] = df["date_added"].dt.year
df.groupby(["type", "year"]).size().sort_values(ascending=False).plot(kind="bar", figsize=(15,5))
plt.savefig("outputs/movies_and_shows_added_every_year.png")
plt.show()

df['country'].value_counts().head(10).plot(figsize=(8,5), kind="bar")
plt.title("Top 10 countries by netflix content.")
plt.ylabel("count")
plt.grid(axis="y", alpha=0.7)
plt.savefig("outputs/countries_by_content.png")
plt.show()

plt.figure(figsize=(15,5))
df["release_year"].value_counts().plot()
plt.title("content released each year")
plt.savefig("outputs/yearly_content_release.png")
plt.show()

content_by_time = df.groupby(df["date_added"].dt.year)["show_id"].count()
content_by_time.plot(title="content added each year", figsize=(10,5), marker=".", ms=10)
plt.xlabel("Year")
plt.ylabel("content count")
plt.grid(alpha=0.7)
plt.savefig("outputs/yearly_content_addition.png")
plt.show()

cumulative = df.groupby(df["date_added"].dt.year)["show_id"].count()
plt.figure(figsize=(10,5))
plt.plot(cumulative.cumsum(), marker="o")
plt.title("content growth each year")
plt.xlabel("Year")
plt.ylabel("total content count")
plt.grid(alpha=0.7)
plt.savefig("outputs/yearly_content_growth.png")
plt.show()

most_common_ratings = df["rating"].value_counts()
most_common_ratings.plot(kind="bar", figsize=(10,4), title="Most common ratings")
plt.ylabel("count")
plt.grid(axis="y", alpha=0.7)
plt.savefig("outputs/most_common_ratings.png")
plt.show()

most_common_genres = df["listed_in"].str.split(", ").explode().value_counts().head(10)
most_common_genres.plot(kind="bar", figsize=(10,4), title="Most common genres")
plt.ylabel("count")
plt.grid(axis="y", alpha=0.7)
plt.savefig("outputs/most_common_genres.png")
plt.show()

df["director"].value_counts().head(10).plot(kind="bar", figsize=(10,4))
plt.ylabel("count")
plt.grid(axis="y", alpha=0.7)
plt.savefig("outputs/director_content_count.png")
plt.show()

lg.info("analysis and visualization done.")
