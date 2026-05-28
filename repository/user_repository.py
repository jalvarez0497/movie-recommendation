"""
* Name         : user_repository.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : This file is to get or create my user information into the user table.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.
"""

from db_creation.database_creation import db_connection

# get_user_name method search in the user table by the username
def get_user_name(user_name: str) -> tuple | None:
    connection = db_connection()

    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT user_id, user_name FROM users WHERE user_name = ?;",
            (user_name,)
        )
        row = cursor.fetchone()
        return row
    finally:
        connection.close()

"""
get_or_create_user retrieve the user information 
if the user doesn't exist, create a new user
"""
def get_or_create_user(user_name: str) -> int:
    connection = db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT user_id FROM users WHERE user_name = ?;",
            (user_name,)
        )
        row = cursor.fetchone()

        if row is not None:
            return row[0]

        cursor.execute(
            "INSERT INTO users (user_name) VALUES (?);",
            (user_name,)
        )
        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()