import movie_storage_sql as storage

def read_HTML(file_path):
  """ Reads the data from the HTML file"""
  with open(file_path, "r", encoding="utf-8") as handle:
    return handle.read()


def serialize_movie_grid(movie_name, data):
  """
  Serializes movie data to be presented in the HTML.
  Pass both movie_name and its data (dict).
  """
  HTML_text = ""
  try:

    HTML_text += '  <li>\n'
    HTML_text += '    <div class="movie">\n'
    HTML_text += f'      <img class="movie-poster" src="{data["poster"]}" />\n'
    HTML_text += f'      <div class="movie-title">{movie_name}</div>\n'
    HTML_text += f'      <div class="movie-year">{data["year"]}</div>\n'
    HTML_text += '    </div>\n'
    HTML_text += '  </li>\n'

  except KeyError:
    HTML_text += "\n"

  return HTML_text


def generate_web():
  """
  This is the function where the functions will be called and executed to generate a website.
  """

  old_HTML = read_HTML("index_template.html")

  # to store the HTML text
  HTML_output = ""

  # loading movies from the storage
  movies = storage.list_movies()

  for movie, data in movies.items():
    HTML_output += serialize_movie_grid(movie, data)


  # Replacing the animal info is the old HTML Template
  new_HTML = old_HTML.replace("__TEMPLATE_MOVIE_GRID__", HTML_output)

  final_HTML = new_HTML.replace("__TEMPLATE_TITLE__", "Zahra's Cinematic Choices")


  # Creating a new HTML file with the new HTML text
  with open("movies_choice.html", "w") as movies_HTML:
    movies_HTML.write(final_HTML)


if __name__ == "__main__":
  generate_web()