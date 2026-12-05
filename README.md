# Datankäsittely2026_Soveltava_tehtävä

## Käyttöönotto

Suorita komennot PowerShell-terminaalissa projektikansiossa.

### 1. Luo virtuaaliympäristö ja asenna riippuvuudet

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Aktivoi virtuaaliympäristö uudelleen, kun avaat uuden terminaalin.

### 2. Hanki data

Hanki projektissa käytetty Steam-pelien CSV-tiedosto ja sijoita se projektikansioon nimellä `games.csv`. Linkit löytyy raportin lopusta.

CSV-tiedostoa ja `games.db`-tietokantaa ei ole tallennettu Git-repositorioon, ne oli liian suuria.

### 3. Luo tietokannan taulut

```powershell
python -m alembic upgrade head
```

Alembic luo `games.db`-tietokantaan pelien ja genrejen taulut. Tämä vaihe tehdään ennen Dagster-putkea.

### 4. Aja dataputki

```powershell
dagster dev -f pipeline.py
```

Avaa terminaalissa näkyvä Dagsterin osoite selaimessa ja käynnistä `games_pipeline`-työ. Odota, että ajo onnistuu.

Putki tuo CSV:stä uudet pelit tietokantaan, käsittelee pelitiedot ja tallentaa tulokset `transformed_games`-tauluun. Olemassa olevat pelit ohitetaan CSV-tuonnissa, joten niiden tietoja ei päivitetä CSV:stä. Käsiteltyjen tulosten taulu korvataan jokaisella putken ajolla.

### 5. Käynnistä sovellus

Avaa terminaali projektikansioon, aktivoi siinä virtuaaliympäristö ja käynnistä sovellus:

```powershell
.\.venv\Scripts\Activate.ps1
python -m streamlit run app.py
```

Avaa terminaalissa näkyvä Streamlit-osoite selaimessa. Sovellus tarvitsee onnistuneen Dagster-ajon luoman `transformed_games`-taulun.

## Erilliset skriptit

Aktivoidussa virtuaaliympäristössä voit ajaa myös seuraavat skriptit projektikansiosta:

```powershell
python analyze_games.py
python add_game.py
python update_game.py
```

- `analyze_games.py` tulostaa pelitietojen analyysiä.
- `add_game.py` lisää tiedostossa määritellyn pelin ilman genrejä. Muokkaa tiedot ensin ja varmista, että `app_id` on uusi; samaa peliä ei voi lisätä uudelleen samalla tunnuksella.
- `update_game.py` päivittää tiedostossa määritellyn pelin hinnan. Muokkaa tunnus ja hinta ensin.

Kun lisäät tai muokkaat pelin tietoja, aja Dagster-putki uudelleen, jotta muutokset päivittyvät sovelluksen käyttämään `transformed_games`-tauluun.
