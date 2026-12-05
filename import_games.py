import csv
import sqlite3

csv.field_size_limit(10_000_000)

with sqlite3.connect("games.db") as db, open(
    "games.csv", encoding="utf-8-sig", newline=""
) as file:
    db.executescript("""
        PRAGMA foreign_keys = ON;
    """)

    reader = csv.reader(file)
    headers = next(reader)

    if headers[7] != "DiscountDLC count":
        raise ValueError("Unexpected CSV header")
    headers[7:8] = ["Discount", "DLC count"]

    for number, values in enumerate(reader, start=2):
        if len(values) != len(headers):
            raise ValueError(f"Incorrect number of fields on row {number}")

        row = dict(zip(headers, values))
        db.execute(
            "INSERT INTO games VALUES (?, ?, ?, ?, ?, ?)",
            (
                row["AppID"],
                row["Name"],
                row["Release date"],
                row["Price"] or None,
                row["Positive"] or None,
                row["Negative"] or None,
            ),
        )

        for genre in set(row["Genres"].split(",")) - {""}:
            genre = genre.strip()
            if genre:
                db.execute("INSERT OR IGNORE INTO genres(name) VALUES (?)", (genre,))
                db.execute(
                    "INSERT OR IGNORE INTO game_genres "
                    "SELECT ?, genre_id FROM genres WHERE name = ?",
                    (row["AppID"], genre),
                )

print("Database created!")