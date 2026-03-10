import storage.movie_storage_sql as storage
import requests
import utils.website_generator
import os
from dotenv import load_dotenv
import sys

load_dotenv()
API_KEY = os.getenv('API_KEY')

def command_list_movies():
    """This function retrieves and displays all movies from the SQL database."""

    movies = storage.list_movies()

    print(f"\033[92m{len(movies)} movies in total\033[0m")
    for movie, data in movies.items():

        print(f"\033[92m{movie} ({data['year']}): {data['rating']} Poster :{data['poster']}\033[0m")


def command_add_movie():
    """
    This function prompts user to enter a movie's name, checks if it already exists in the SQL Database
    and adds it there if it doesn't exist already, using the predefined functions in the movie_storage_sql file.
    """
    # Loading the SQL Database using the movie_storage_sql file
    movies = storage.list_movies()

    movie = input("\033[95mEnter movie name: \033[0m")

    if movie.strip() == "":
        print("\033[91mPlease enter a valid name!\033[0m")


    for title in movies:
        if movie.lower() == title.lower():
            print(f"\033[92mThe Movie {movie} already exist!\033[0m")
            return None


    api_url = f"https://www.omdbapi.com/?t={movie}&apikey={API_KEY}"
    response = requests.get(api_url)

    # Error Handling if website isn't accessible
    if response.status_code == requests.codes.ok:
        movie_data = response.json()

        title = movie_data.get("Title")
        year = int(movie_data.get("Year"))
        if movie_data.get("imdbRating") == "N/A":
            rating = 0.0
        else:
            rating = float(movie_data.get("imdbRating"))

        poster = movie_data.get("Poster")

        # Adding in the SQL Database
        storage.add_movie(title, year, rating, poster)
        print(f"\033[92mMovie {title} successfully added.\033[0m")
        return None

    else:
        print(f"Error : ", response.status_code, response.text)
        return None


def command_remove_movie():
    """
    This function prompts user to enter a movie's name, checks if it already exists in the SQL Database
    and deletes it there if it exists there, using the predefined functions in the movie_storage_sql file.
    """

    # Loading the Database using the movie_storage_sql file
    movies = storage.list_movies()

    movie = input("\033[95mEnter movie name: \033[0m")

    found = False # flag to indicate found or not found status

    if movie.strip() == "":
        print("\033[91mPlease enter a valid name!\033[0m")

    for title in movies:
        if movie.lower() == title.lower():
            # Deleting the movie from the Database
            storage.delete_movie(title)
            print(f"\033[92mMovie {title} successfully deleted.\033[0m")
            found = True
            return None

    if not found:
        print(f"\033[91mMovie {movie} doesn't exist!\033[0m")
        return None


def command_update_movies():
    """
    This function prompts user to enter a movie's name, checks if it already exists in the SQL Database
    and updates its rating using the predefined functions in the movie_storage_sql file.
    """

    # Loading the Database using the movie_storage_sql file
    movies = storage.list_movies()

    movie = input("\033[95mEnter movie name: \033[0m")
    found = False # flag to indicate found or not found status

    if movie.strip() == "":
        print("\033[91mPlease enter a valid name!\033[0m")

    for title in movies:
        if movie.lower() == title.lower():
            try:
                found = True
                rating = float(input("\033[95mEnter the new movie rating: \033[0m"))

                # Updating the rating in the SQL Database
                storage.update_movie(title, rating)

                print(f"\033[92mMovie {title} updated.\033[0m")
                return None

            except ValueError:
                print(f"\033[91mPlease enter a numeric value\033[0m")

    if not found:
        print(f"\033[91mMovie {movie} doesn't exist!\033[0m")
        return None


def command_generate_website():
    """
    This function generates website of the SQL database for a better graphic presentation.
    """
    website_generator.generate_web()

    # Printing the successful website generation message
    print("Website was successfully generated to the file movies_choice.html.")
    return None


def exit_menu():
    """
    This function exits program from command line interface (CLI) using the sys module.
    """

    print("\033[92mBye\033[0m")
    sys.exit(0)


def print_menu():
    """
    This function prints the command line interface (CLI) menu of the program.
    """
    print("\033[94m** ** ** ** ** My Movies Database ** ** ** ** **\033[0m")

    print("\033[94mMenu: \033[0m")
    print("\033[94m0. Exit")
    print("\033[94m1. List Movies\033[0m")
    print("\033[94m2. Add Movie\033[0m")
    print("\033[94m3. Delete Movie\033[0m")
    print("\033[94m4. Update Movie\033[0m")
    print("\033[94m5. Generate Website\033[0m")

    return None

def user_input():
    """
    This function directs the program flow to the correct function based on the user input.
    """
    try:
        user_choice = int(input("\033[95mEnter choice (0-5): "))

        if user_choice == 0:
            exit_menu()
        elif user_choice == 1:
            command_list_movies()
        elif user_choice == 2:
            command_add_movie()
        elif user_choice == 3:
            command_remove_movie()
        elif user_choice == 4:
            command_update_movies()
        elif user_choice == 5:
            command_generate_website()
        else:
            print("\033[91mOption not available. Please enter a number from 0-9.\033[0m")

    except ValueError:
        print("\033[91mInvalid input. Please enter a numeric value.\033[0m")


