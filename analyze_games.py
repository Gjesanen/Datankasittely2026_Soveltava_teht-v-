import sqlite3
import pandas as pd

with sqlite3.connect("file:games.db?mode=ro", uri=True) as db:
    games = pd.read_sql_query("SELECT * FROM games", db)
    genre_counts = pd.read_sql_query(
        """
        SELECT genres.name AS genre, COUNT(*) AS game_count
        FROM genres
        JOIN game_genres ON genres.genre_id = game_genres.genre_id
        GROUP BY genres.genre_id, genres.name
        ORDER BY game_count DESC, genres.name
        """,
        db,
    )


games["name"] = games["name"].str.strip().replace("", pd.NA)

print("Puuttuvat arvot:")
print(games.isna().sum())

print("Päällekkäiset peli-ID:t:", games.duplicated(subset=["app_id"]).sum())

for column in ["price", "positive", "negative"]:
    print(f"Negatiiviset arvot ({column}):", (games[column] < 0).sum())

games["total_reviews"] = games["positive"] + games["negative"]
games["positive_percentage"] = (
    games["positive"] / games["total_reviews"].where(games["total_reviews"] > 0) * 100
).round(1)

games["price_category"] = pd.Series(pd.NA, index=games.index, dtype="string")
games.loc[games["price"] == 0, "price_category"] = "Ilmainen"
games.loc[(games["price"] > 0) & (games["price"] < 10), "price_category"] = "Alle 10"
games.loc[games["price"] >= 10, "price_category"] = "10 tai yli"

games["release_year"] = pd.to_datetime(
    games["release_date"], format="%b %d, %Y", errors="coerce"
).dt.year.astype("Int64")

print("Number of games:", len(games))
print(
    games[[
        "name", "price", "price_category", "release_year",
        "total_reviews", "positive_percentage",
    ]].head().to_string(index=False)
)

print("\nGames by genre:")
print(genre_counts.to_string(index=False))