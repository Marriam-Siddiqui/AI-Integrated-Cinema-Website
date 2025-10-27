from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import numpy as np

# Hardcoded movie data
movies = [
    {"title": "Star", "genre": "Sci-Fi", "showtimes": ["3PM", "9PM"]},
    {"title": "Pulp Fiction", "genre": "Crime", "showtimes": ["5PM", "11PM"]},
]

@api_view(['GET'])
def get_movies(request):
    return Response({"movies": movies})


# Training data for the AI
X_train = np.array([
    "what sci-fi movies are there",
    "when is inception playing",
    "show me crime movies",
    "what time is pulp fiction",
])
y_train = np.array(["ask_genre", "ask_showtime", "ask_genre", "ask_showtime"])

# Train the model
vectorizer = CountVectorizer()
X_vec = vectorizer.fit_transform(X_train)
clf = MultinomialNB().fit(X_vec, y_train)

def predict_intent(text):
    return clf.predict(vectorizer.transform([text]))[0]

@api_view(['POST'])
def chat(request):
    user_msg = request.data.get('message').lower()
    intent = predict_intent(user_msg)
    
    if intent == "ask_genre":
        genre = "sci-fi" if "sci-fi" in user_msg else "crime"
        filtered = [m for m in movies if m["genre"].lower() == genre]
        response = f"{genre} movies: " + ", ".join([m["title"] for m in filtered])
    elif intent == "ask_showtime":
        movie = next((m for m in movies if m["title"].lower() in user_msg), None)
        response = f"{movie['title']} plays at {', '.join(movie['showtimes'])}" if movie else "Movie not found."
    else:
        response = "Ask about genres or showtimes!"
    
    return Response({"response": response})
