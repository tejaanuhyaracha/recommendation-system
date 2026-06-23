movies = {
    "action": ["John Wick", "Avengers", "Mad Max"],
    "comedy": ["Mr. Bean", "Home Alone", "The Mask"],
    "horror": ["Insidious", "Annabelle", "The Conjuring"],
    "sci-fi": ["Interstellar", "The Matrix", "Inception"]
}

print("===== Movie Recommendation System =====")
print("Available genres:")
print("action")
print("comedy")
print("horror")
print("sci-fi")

genre = input("Enter your favorite genre: ").lower()

if genre in movies:
    print("\nRecommended Movies:")
    for movie in movies[genre]:
        print("-", movie)
else:
    print("Genre not found!")