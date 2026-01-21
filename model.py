import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("movies.csv")

# Combine genres and overview into a single text feature
movies['combined'] = movies['genres'] + " " + movies['overview']

# Convert text into vectors
vectorizer = TfidfVectorizer(stop_words='english')
vectors = vectorizer.fit_transform(movies['combined'])

# Compute cosine similarity between all movies
similarity = cosine_similarity(vectors)

# Function to recommend movies
def recommend(movie_name):
    if movie_name not in movies['title'].values:
        return []

    index = movies[movies['title'] == movie_name].index[0]

    # List of tuples: (movie_index, similarity_score)
    scores = list(enumerate(similarity[index]))

    # Sort by similarity (highest first)
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    # Get top 5 recommendations (skip the first one — it’s the same movie)
    recommended_movies = []
    for i in scores[1:6]:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies