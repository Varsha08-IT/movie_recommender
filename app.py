from flask import Flask, render_template, request
import pandas as pd
from model import recommend  # import the function we wrote

app = Flask(__name__)

# Load movies dataset
movies = pd.read_csv("movies.csv")
movie_list = movies['title'].values  # list of all movie titles for dropdown

@app.route("/", methods=["GET", "POST"])
def home():
    selected_movie = None
    recommendations = []

    if request.method == "POST":
        selected_movie = request.form["movie"]
        recommendations = recommend(selected_movie)

    return render_template(
        "index.html",
        movie_list=movie_list,
        recommendations=recommendations,
        selected_movie=selected_movie
    )

if __name__ == "__main__":
    app.run(debug=True)