import sqlite3
from contextlib import closing

import pandas as pd
from dagster import job, op

from transform_games import prepare_games


@op
def load_games() -> pd.DataFrame:
    with closing(sqlite3.connect("file:games.db?mode=ro", uri=True)) as db:
        return pd.read_sql_query("SELECT * FROM games", db)


@op
def transform_games(context, games: pd.DataFrame) -> pd.DataFrame:
    transformed = prepare_games(games)
    context.log.info(f"Processed {len(transformed)} games")
    return transformed

@op
def save_games(context, games: pd.DataFrame):
    with closing(sqlite3.connect("file:games.db?mode=rw", uri=True)) as db:
        games.to_sql("transformed_games", db, if_exists="replace", index=False)

    context.log.info(f"Saved {len(games)} games to transformed_games")

@job
def games_pipeline():
    transformed = transform_games(load_games())
    save_games(transformed)