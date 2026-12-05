import sqlite3
from contextlib import closing

import pandas as pd
from dagster import job, op

from import_games import import_games_from_csv
from transform_games import prepare_games


@op
def import_csv(context) -> int:
    imported, skipped = import_games_from_csv()
    context.log.info(f"Imported {imported} games; skipped {skipped} existing games")
    return imported


@op
def load_games(context, imported_count: int) -> pd.DataFrame:
    context.log.info(f"Loading games after importing {imported_count} new games")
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

    context.log.info(f"Saved {len(games)} games")


@job
def games_pipeline():
    imported = import_csv()
    games = load_games(imported)
    transformed = transform_games(games)
    save_games(transformed)