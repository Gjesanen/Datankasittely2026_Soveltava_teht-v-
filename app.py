import streamlit as st
import sqlite3
from contextlib import closing
import pandas as pd
from transform_games import prepare_games

st.set_page_config(page_title="Steam games", layout="wide")
st.title("Steam games")
st.write("My game data dashboard")
with closing(sqlite3.connect("file:games.db?mode=ro", uri=True)) as db:
    games = pd.read_sql_query("SELECT * FROM games", db)
    game_genres = pd.read_sql_query(
        """
        SELECT game_genres.app_id, genres.name AS genre
        FROM game_genres
        JOIN genres ON game_genres.genre_id = genres.genre_id
        """,
        db,
    )

search = st.text_input("Search for a game")

games = prepare_games(games)

filtered_games = games[
    games["name"].str.contains(search, case=False, na=False, regex=False)
]

genre_options = ["All"] + sorted(game_genres["genre"].dropna().unique().tolist())
selected_genre = st.selectbox("Choose a genre", genre_options)

if selected_genre != "All":
    genre_game_ids = game_genres.loc[
        game_genres["genre"] == selected_genre, "app_id"
    ]
    filtered_games = filtered_games[filtered_games["app_id"].isin(genre_game_ids)]

price = st.selectbox(
    "Price range",
    ["All prices", "Free", "Under 10", "10 or more"],
)

if price == "Free":
    filtered_games = filtered_games[filtered_games["price"] == 0]
elif price == "Under 10":
    filtered_games = filtered_games[
        (filtered_games["price"] > 0) & (filtered_games["price"] < 10)
    ]
elif price == "10 or more":
    filtered_games = filtered_games[filtered_games["price"] >= 10]

valid_years = games["release_year"].dropna()

if valid_years.empty:
    st.warning("No valid release years are available.")
else:
    first_year = int(valid_years.min())
    last_year = int(valid_years.max())

    if first_year == last_year:
        st.caption(f"Only one release year is available: {first_year}.")
    else:
        selected_years = st.slider(
            "Release years",
            first_year,
            last_year,
            (first_year, last_year),
        )

        if selected_years != (first_year, last_year):
            filtered_games = filtered_games[
                filtered_games["release_year"].between(*selected_years)
            ]

minimum_positive = st.slider("Minimum positive reviews (%)", 0, 100, 0)

if minimum_positive > 0:
    filtered_games = filtered_games[
        filtered_games["positive_percentage"] >= minimum_positive
    ]

st.write("Matching games:", len(filtered_games))
st.dataframe(filtered_games.head(10), alt="First ten matching games")

