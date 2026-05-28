"""
* Name         : main.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : This is my main file where I run my project.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.
"""

import random

from api.api_request import fetch_movie_details
from db_creation.database_creation import db_connection
from generator.movie_generator import movie_generator
from repository.movie_repository import get_distinct_genres, get_unseen_movies_by_genre
from repository.recommendation_repository import log_recommendation
from repository.user_repository import get_or_create_user


def main():
    global chosen_genre, num_recs
    print("Welcome to the Movie Recommendation Program!")

    user_name = input("Please enter your name: ").strip().lower()
    if not user_name:
        user_name = "Guess"
        print(f"Welcome {user_name}.")

    user_id = get_or_create_user(user_name)
    print(f"Hello, {user_name}!")

    connection = db_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM movies;")
        (movie_count,) = cursor.fetchone()
    finally:
        connection.close()

    run_program = True
    # While loop to run the program until the user decide to quit.
    while run_program:
        print("\nAvailable genres:")
        genre_list = get_distinct_genres()

        for idx, g in enumerate(genre_list, start=1):
            print(f"{idx}. {g}")

        valid_genre = True
        # While loop to validate genre selection
        while valid_genre:
            choice = input("\nEnter the number of the genre you want: ").strip()
            if not choice.isdigit():
                print("Invalid input. Please enter a valid number selection.")
                continue

            choice = int(choice)
            if choice < 1 or choice > len(genre_list):
                print("Invalid genre number. Try again.")
                continue
            else:
                chosen_genre = genre_list[choice - 1]
                print(f"\nYou selected genre: {chosen_genre}")
                valid_genre = False

        valid_number_of_movies = True
        # While loop to validate how many recommended movies the user wants.
        while valid_number_of_movies:

            number_of_movies = input("\nHow many different movie recommendations would you like? ").strip()
            if not number_of_movies.isdigit():
                print("Invalid input. Please provide a number.")
                continue

            num_recs = int(number_of_movies)

            if num_recs <= 0:
                print("Number of recommendations must be at least 1. Exiting.")
                continue
            else:
                valid_number_of_movies = False

        unseen_movies = get_unseen_movies_by_genre(user_id, chosen_genre)

        random.shuffle(unseen_movies)

        gen = movie_generator(unseen_movies)

        selected_movies: list[tuple[int, str, str]] = []
        for _ in range(num_recs):
            movie = next(gen, None)
            if movie is None:
                break
            selected_movies.append(movie)

        if not selected_movies:
            print(f"\nNo movies available to recommend for '{chosen_genre}' genre.")
            return

        print(f"\nHere are your {len(selected_movies)} recommendation's for '{chosen_genre}' genre:\n")

        for index, movie in enumerate(selected_movies, start=1):
            movie_id, title, genres_text = movie

            log_recommendation(user_id, movie_id)

            api_details = fetch_movie_details(title)

            print(f"{index}. {title}")
            print(f"Genres: {genres_text}")
            print(f"Movie ID: {movie_id}")

            if api_details:
                print("--- Additional detail's about the movie from OMDb API ---")
                print(f"Year: {api_details.get('year')}")
                print(f"Rated: {api_details.get('rated')}")
                print(f"Runtime: {api_details.get('runtime')}")
                print(f"IMDb Rating: {api_details.get('imdb_rating')}")
                print(f"Plot: {api_details.get('plot')}")
            else:
                print("No additional information was found from OMDb.")

            print()

        print(f"All recommendations have been saved to your history {user_name}. Enjoy the movies!")

        keep_running = input(f"\n{user_name} Would you like another recommendation? (y/n): ").strip().lower()

        if keep_running == "n" or keep_running == "no":
            print(f"\nThanks for using the movie recommendation program {user_name}. Goodbye!")
            run_program = False
        else:
            continue


if __name__ == "__main__":
    main()