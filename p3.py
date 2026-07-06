"""
Project 3: AI Recommendation Logic
-------------------------------------
Goal: Create a simple recommendation system based on user preferences.

Key Skills demonstrated:
- Logic building (scoring and ranking)
- Pattern matching (comparing user interests to item attributes)
- Recommendation concepts (content-based filtering, similarity scoring)

Approach: Content-based filtering.
Each movie has a set of genre tags. The user picks their favorite
genres, and we recommend movies whose tags overlap the most with
the user's preferences (measured using Jaccard similarity).
"""

# ---------------------------------------------------------------
# STEP 1: A small dataset of items (movies) with genre tags.
# In a real system this would come from a database or CSV file,
# but a small hardcoded dataset is enough to demonstrate the logic.
# ---------------------------------------------------------------
MOVIES = [
    {"title": "The Dark Knight",        "genres": {"action", "crime", "drama"}},
    {"title": "Inception",              "genres": {"action", "sci-fi", "thriller"}},
    {"title": "The Notebook",           "genres": {"romance", "drama"}},
    {"title": "Interstellar",           "genres": {"sci-fi", "drama", "adventure"}},
    {"title": "The Hangover",           "genres": {"comedy"}},
    {"title": "Toy Story",              "genres": {"animation", "comedy", "family"}},
    {"title": "John Wick",              "genres": {"action", "thriller"}},
    {"title": "La La Land",             "genres": {"romance", "musical", "drama"}},
    {"title": "Get Out",                "genres": {"horror", "thriller", "mystery"}},
    {"title": "The Grand Budapest Hotel","genres": {"comedy", "adventure", "drama"}},
    {"title": "Coco",                   "genres": {"animation", "family", "adventure"}},
    {"title": "A Quiet Place",          "genres": {"horror", "thriller", "sci-fi"}},
]

ALL_GENRES = sorted({genre for movie in MOVIES for genre in movie["genres"]})


# ---------------------------------------------------------------
# STEP 2: Similarity scoring function
# Jaccard similarity = (shared genres) / (total unique genres between
# the user's preferences and the movie's genres).
# This is a simple, well-known way to measure how similar two sets are.
# ---------------------------------------------------------------
def jaccard_similarity(set_a, set_b):
    if not set_a or not set_b:
        return 0.0
    intersection = len(set_a & set_b)
    union = len(set_a | set_b)
    return intersection / union


# ---------------------------------------------------------------
# STEP 3: Recommendation logic
# Score every movie against the user's preferences, then sort by
# score (highest similarity first) and return the top N matches.
# ---------------------------------------------------------------
def recommend_movies(user_genres, top_n=5):
    scored_movies = []
    for movie in MOVIES:
        score = jaccard_similarity(user_genres, movie["genres"])
        if score > 0:  # only keep movies with at least some overlap
            scored_movies.append((movie["title"], movie["genres"], score))

    # Sort by similarity score, descending
    scored_movies.sort(key=lambda item: item[2], reverse=True)
    return scored_movies[:top_n]


# ---------------------------------------------------------------
# STEP 4: Take user input (their genre preferences)
# ---------------------------------------------------------------
def get_user_preferences():
    print("Available genres:")
    print(", ".join(ALL_GENRES))
    print()
    raw_input_str = input("Enter your favorite genres, separated by commas: ")

    # Clean and validate the input against known genres
    chosen = {g.strip().lower() for g in raw_input_str.split(",") if g.strip()}
    valid = chosen & set(ALL_GENRES)
    invalid = chosen - valid

    if invalid:
        print(f"\n(Ignoring unrecognized genres: {', '.join(invalid)})")

    return valid


# ---------------------------------------------------------------
# STEP 5: Display recommended items
# ---------------------------------------------------------------
def display_recommendations(recommendations):
    print("\n" + "=" * 50)
    print(" Recommended for you")
    print("=" * 50)

    if not recommendations:
        print("No matches found. Try different or more genres.")
        return

    for rank, (title, genres, score) in enumerate(recommendations, start=1):
        print(f"{rank}. {title}  (match: {score:.0%})  -- genres: {', '.join(sorted(genres))}")


# ---------------------------------------------------------------
# STEP 6: Main program loop
# ---------------------------------------------------------------
def run_recommender():
    print("=" * 50)
    print(" AI Movie Recommendation System")
    print("=" * 50)

    while True:
        user_genres = get_user_preferences()

        if not user_genres:
            print("\nNo valid genres entered. Please try again.\n")
            continue

        recommendations = recommend_movies(user_genres, top_n=5)
        display_recommendations(recommendations)

        again = input("\nWould you like another recommendation? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nThanks for using the recommender. Goodbye!")
            break
        print()


if __name__ == "__main__":
    run_recommender()