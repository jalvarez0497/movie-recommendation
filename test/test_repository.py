"""
* Name         : test_repository.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : Testing the get_or_create_user method.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""

import tempfile
import unittest
from pathlib import Path

from db_creation import database_creation
from repository.user_repository import get_or_create_user


class UserRepositoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp_dir = tempfile.TemporaryDirectory()
        cls._temp_dir = temp_dir
        temp_db_path = Path(temp_dir.name) / "test_movies.db"

        database_creation.DATABASE_PATH = temp_db_path

        connection = database_creation.db_connection()
        try:
            database_creation.create_tables(connection)
        finally:
            connection.close()

    @classmethod
    def tearDownClass(cls):
        cls._temp_dir.cleanup()

    def test_get_or_create_user_creates_and_reuses_same_id(self):
        username = "TestUser"

        first_id = get_or_create_user(username)
        second_id = get_or_create_user(username)

        self.assertIsInstance(first_id, int)
        self.assertEqual(first_id, second_id, "User ID should be the same for the same username")


if __name__ == "__main__":
    unittest.main()
