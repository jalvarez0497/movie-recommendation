"""
* Name         : movie_generator.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : In this file I created a generator to yield the movie details one at a time.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""

def movie_generator(movies):
    for movie in movies:
        yield movie