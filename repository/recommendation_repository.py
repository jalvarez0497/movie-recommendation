"""
* Name         : recommendation_repository.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : This file is to insert data into my recommendationLog table.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.
"""

from datetime import datetime

from db_creation.database_creation import db_connection

def log_recommendation(user_id, movie_id):
    connection = db_connection()

    try:
        cursor = connection.cursor()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(
            """
            INSERT INTO recommendationsLog (user_id, movie_id, time_log)
                VALUES (?, ?, ?);
            """,
            (user_id, movie_id, timestamp)
        )
        connection.commit()

    finally:
        connection.close()


def get_movies_recommendations(user_id):
    connection = db_connection()

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT movie_id, user_id, time_log
            FROM recommendationsLog
                WHERE user_id = ?
                ORDER BY time_log DESC;
            """,
            (user_id,)
        )
        return cursor.fetchall()

    finally:
        connection.close()