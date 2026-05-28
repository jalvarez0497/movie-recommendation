"""
* Name         : database_creation.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : This file is to set up the database with the three tables: movies, users, recommendationLog.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.
"""

from pathlib import Path
import sqlite3
import csv

"""
Setting Paths to the movie_recommendation_program, this way we can run the program from any computer and from anywhere
we decide to run the script.
"""
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FOLDER = PROJECT_ROOT / "data"
DATABASE_FOLDER = PROJECT_ROOT / "database"

MOVIES_CSV = DATA_FOLDER / "movies.csv"
MOVIES_DATABASE = DATABASE_FOLDER / "movies_database.db"

def db_connection():
    DATABASE_FOLDER.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(MOVIES_DATABASE)
    connection.execute("PRAGMA foreign_keys = ON;")
    return connection

# Creating the movies, users, and recommendationLog tables in our movies_database.db
def create_tables(connection):
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS movies (
            movie_id    INTEGER PRIMARY KEY,
            title       TEXT NOT NULL,
            genres      TEXT
        );
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            user_id     INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name   TEXT NOT NULL UNIQUE
        );
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS recommendationsLog (
            rec_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL,
            movie_id    INTEGER NOT NULL,
            time_log    TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
        );
        """
    )

    connection.commit()

"""
The load_movies_from_csv is opening the csv file in reading mode.
Then Im using a loop to iterate each row of the csv to get the movie_id, title, and genre.
Lastly, the program then proceed to insert each of those values into the movies table.
"""
def load_movies_from_csv(connection, csv_path=MOVIES_CSV):
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found at: {csv_path}")

    cursor = connection.cursor()

    with csv_path.open("r", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)

        rows_inserted = 0
        for row in reader:
            try:
                movie_id = int(row.get("id"))
            except (TypeError, ValueError):
                continue

            title = (row.get("title") or "").strip()
            genres = (row.get("genres") or "").strip()

            if not title:
                continue

            cursor.execute(
                """
                INSERT OR IGNORE INTO movies (movie_id, title, genres)
                VALUES (?, ?, ?);
                """,
                (movie_id, title, genres)
            )
            rows_inserted += 1

        connection.commit()
        return rows_inserted


# Establishing connection with the database
def database_connection():
    connection = db_connection()

    try:
        create_tables(connection)
        load_movies_from_csv(connection)

    finally:
        connection.close()

if __name__ == "__main__":
    database_connection()