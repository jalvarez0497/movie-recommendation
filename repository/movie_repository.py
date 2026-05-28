"""
* Name         : movie_repository.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : This file is used to connect to the database. Then I created a query to select the unique genres from
the movies. Then I join my movie tables with my recommendedLog table using the movie_id. The reason for this is because
I don't want my program to recommend the same movie to the same user.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.
"""

import random
import re

from db_creation.database_creation import db_connection

def get_distinct_genres():
    connection = db_connection()

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT DISTINCT genres FROM movies WHERE genres IS NOT NULL AND genres != '';")
        rows = cursor.fetchall()

        genre_set = set()

        for (genre_str,) in rows:
            parts = re.split(r"[-|,/]", genre_str)
            for p in parts:
                cleaned = p.strip()
                if cleaned:
                    genre_set.add(cleaned)

        return sorted(list(genre_set))

    finally:
        connection.close()


def get_unseen_movies_by_genre(user_id, genre):
    connection = db_connection()

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT m.movie_id, m.title, m.genres
            FROM movies m 
            LEFT JOIN recommendationsLog r 
                ON m.movie_id = r.movie_id
                AND r.user_id = ?
            WHERE m.genres LIKE ?
                AND r.rec_id IS NULL;
            """,
            (user_id, f"%{genre}%")
        )
        return cursor.fetchall()

    finally:
        connection.close()

def choose_random_movie(movies):
    if not movies:
        return None
    return random.choice(movies)