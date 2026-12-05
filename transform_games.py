import pandas as pd


def prepare_games(games):
    games = games.copy()

    games["release_year"] = pd.to_datetime(
        games["release_date"], format="%b %d, %Y", errors="coerce"
    ).dt.year.astype("Int64")

    games["total_reviews"] = games["positive"] + games["negative"]
    games["positive_percentage"] = (
        games["positive"]
        / games["total_reviews"].where(games["total_reviews"] > 0)
        * 100
    )

    return games