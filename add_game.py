import sqlite3
from contextlib import closing

game = (
    5660000,          # app_id: täytyy olla uniikki
    "Example game",
    "Dec 05, 2026",     # Julkaisupäivä
    9.99,               # Hinta
    0,                  # Positiiviset arvostelut
    0,                  # Negatiiviset arvostelut
)

with closing(sqlite3.connect("file:games.db?mode=rw", uri=True)) as db:
    with db:
        db.execute(
            """
            INSERT INTO games
                (app_id, name, release_date, price, positive, negative)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            game,
        )

print("Peli lisätty!")