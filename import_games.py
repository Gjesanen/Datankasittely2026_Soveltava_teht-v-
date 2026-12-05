import csv
import sqlite3
from contextlib import closing


def import_games_from_csv():
    csv.field_size_limit(10_000_000)
    imported = 0
    skipped = 0

    with closing(sqlite3.connect("file:games.db?mode=rw", uri=True)) as db:
        with open("games.csv", encoding="utf-8-sig", newline="") as file:
            db.execute("PRAGMA foreign_keys = ON")
            reader = csv.reader(file)
            headers = next(reader)

            if headers[7] != "DiscountDLC count":
                raise ValueError("Unexpected CSV header")

            headers[7:8] = ["Discount", "DLC count"]

            with db:
                for number, values in enumerate(reader, start=2):
                    if len(values) != len(headers):
                        raise ValueError(f"Incorrect number of fields on row {number}")

                    row = dict(zip(headers, values))
                    cursor = db.execute(
                        """
                        INSERT INTO games
                            (app_id, name, release_date, price, positive, negative)
                        VALUES (?, ?, ?, ?, ?, ?)
                        ON CONFLICT(app_id) DO NOTHING
                        """,
                        (
                            row["AppID"],
                            row["Name"],
                            row["Release date"],
                            row["Price"] or None,
                            row["Positive"] or None,
                            row["Negative"] or None,
                        ),
                    )

                    if cursor.rowcount == 0:
                        skipped += 1
                        continue

                    imported += 1

                    for genre in set(row["Genres"].split(",")) - {""}:
                        genre = genre.strip()
                        if genre:
                            db.execute(
                                "INSERT OR IGNORE INTO genres(name) VALUES (?)",
                                (genre,),
                            )
                            db.execute(
                                """
                                INSERT OR IGNORE INTO game_genres
                                SELECT ?, genre_id FROM genres WHERE name = ?
                                """,
                                (row["AppID"], genre),
                            )

    return imported, skipped