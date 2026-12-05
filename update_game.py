import sqlite3
from contextlib import closing

app_id = 10      # Laita tähän oikea pelin app_id
uusi_hinta = 1.99  # Laita tähän haluttu uusi hinta

with closing(sqlite3.connect("file:games.db?mode=rw", uri=True)) as db:
    with db:
        cursor = db.execute(
            "UPDATE games SET price = ? WHERE app_id = ?",
            (uusi_hinta, app_id),
        )

    if cursor.rowcount == 0:
        print("Peliä ei löytynyt.")
    else:
        print("Hinta päivitetty.")