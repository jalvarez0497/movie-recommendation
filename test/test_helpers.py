"""
* Name         : test_helpers.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : This test unit is testing the generator too test if the generator is yielding movie details.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""

import unittest

from generator.movie_generator import movie_generator


class MovieGeneratorTests(unittest.TestCase):
    def test_movie_generator_yields_in_order_and_stops(self):
        movies = [
            (1, "Movie A", "Action"),
            (2, "Movie B", "Comedy"),
            (3, "Movie C", "Drama"),
        ]

        gen = movie_generator(movies)

        self.assertEqual(next(gen), (1, "Movie A", "Action"))
        self.assertEqual(next(gen), (2, "Movie B", "Comedy"))
        self.assertEqual(next(gen), (3, "Movie C", "Drama"))

        self.assertIsNone(next(gen, None))


if __name__ == "__main__":
    unittest.main()
