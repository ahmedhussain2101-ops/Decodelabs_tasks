# Decodelabs_tasks
 This contains the projects related to artificial intelligence using python
In project 1 saved as the file p1:
Project Overview
This project is a Rule-Based CLI (Command Line Interface) Chatbot built in Python. Instead of using advanced machine learning or neural networks, it relies on static conditional logic (if/elif/else statements) to simulate a conversation. It operates entirely within the terminal, prompting the user for input and serving immediate, predefined answers based on recognized keywords.

Key Core Concepts
1. Text Normalization
Before evaluating what the user typed, the code cleans the input data:

Python
message = user_input.lower().strip()
.lower(): Converts all text to lowercase so that "HELLO", "Hello", and "hello" are all treated exactly the same.

.strip(): Removes any accidental leading or trailing spaces (e.g., " hi " becomes "hi").

2. Keyword Matching (The "Brain")
The chatbot uses an if-elif-else chain to determine its response:

Exact Matches: For greetings ("hi") or exits ("bye"), it checks if the message is exactly in a specified list using if message in [...].

Keyword Extraction: For queries like weather or jokes, it checks if a specific keyword exists anywhere inside the sentence using the in operator (e.g., if the user types "tell me a joke", it catches the word "joke").

Fallback Response (else): If the user types something the code doesn't recognize, it defaults to a polite error message ("Sorry, I do not understand that...").

3. Interactive Loop
The application keeps the conversation going using a while True: loop. This creates an infinite cycle of:

Asking for user input.

Generating a response.

Printing the response.

Checking if the user typed an exit command (bye, exit, quit) to break the loop and end the program.

Code Architecture Breakdown
chatbot_response(user_input): The core logic function. It handles data processing and string matching, returning the appropriate bot response.

main(): The application driver. It manages the user interface (the terminal display), handles the infinite loop, and checks for the exit trigger.

if __name__ == "__main__":: A standard Python safeguard. It ensures that the main() function only runs if this specific script is executed directly, preventing it from running automatically if it's ever imported into another file.

Project Use Case & Limitations
What it's great for: An excellent beginner project for practicing Python fundamentals like functions, loops, string manipulation, and conditional control flow.

Limitations: It lacks contextual awareness. It cannot remember what you said two lines ago, and if a user makes a typo (e.g., "helo"), the chatbot will fail to recognize the intent.


In project 2 saved as file p2:
Here is a detailed, step-by-step breakdown of this Machine Learning project.

---

## Project Overview

This project demonstrates a classic **Supervised Machine Learning pipeline** using Python. The goal is to classify Iris flowers into one of three species (*Setosa, Versicolor, or Virginica*) based on four physical measurements: sepal length, sepal width, petal length, and petal width.

Instead of hardcoded rules, this script uses the **K-Nearest Neighbors (KNN)** algorithm to look at historical data, find patterns, and make predictions on new data.

---

## Detailed Pipeline Breakdown

### Step 1: Data Ingestion & Exploration

The script loads the famous **Iris Dataset** from `scikit-learn` and converts it into a `pandas` DataFrame.

* It checks the data's shape ($150 \text{ rows} \times 5 \text{ columns}$).
* It uses `.value_counts()` to ensure the dataset is perfectly balanced (50 samples per species).
* It reviews summary statistics (`.describe()`) to understand the spread and average metrics of the flower dimensions.

### Steps 2 & 3: Data Splitting (Features vs. Labels)

The dataset is split into two components:

* **`X` (Features):** The inputs or measurements (sepal/petal dimensions).
* **`y` (Labels):** The target output we want to predict (the species ID: 0, 1, or 2).

It then splits the data into a **Training Set (80%)** to teach the model and a **Testing Set (20%)** to act as an "exam" to grade the model later.

> **Key Detail:** The `stratify=y` parameter ensures that both the training and testing sets get an equal, proportional mix of all three flower species, preventing the model from becoming biased.

### Step 4: Feature Scaling (Data Normalization)

Because the KNN algorithm calculates the literal geometric distance between data points to find "neighbors," features with larger numerical ranges can accidentally dominate the model.

* The script uses `StandardScaler` to normalize the data so all features sit on a similar scale.
* **Data Leakage Avoidance:** The scaler is only "fit" on the training data, ensuring the model has absolutely no sneak peeks at the test data's distribution.

### Steps 5 & 6: Training and Evaluation

* **The Model:** It instantiates a `KNeighborsClassifier` set to look at the 5 closest neighbors (`k=5`). If 4 out of 5 nearby points are *Setosa*, it classifies the new point as *Setosa*.
* **Training:** `model.fit()` feeds the scaled training features and answers into the algorithm.
* **Evaluation:** The script uses the test set to generate performance metrics:
* **Accuracy Score:** The overall percentage of correct guesses.
* **Classification Report:** Displays deeper metrics like Precision and Recall for each individual species.
* **Confusion Matrix:** A grid showing exactly where the model guessed correctly and where it confused one species for another.



### Step 7: Inference (Predicting New Data)

To prove the model is functional, a brand-new list of raw measurements `[5.1, 3.5, 1.4, 0.2]` is provided. The script passes it through the exact same scaler, feeds it to the trained model, and maps the numeric prediction back to its human-readable text name (e.g., *setosa*).

---
In project 3 saved as file p3:
Here's a detailed breakdown of how the recommendation system code works:

## Overview
This is a **content-based recommendation system** — one of the two main approaches used in real-world recommender systems (the other being collaborative filtering, which relies on other users' behavior instead of item attributes). It recommends movies to a user based on how closely a movie's characteristics (genres) match the user's stated preferences.

## Core Components

**1. The Dataset (`MOVIES`)**
A small hardcoded list of 12 movies, where each movie is a dictionary with a title and a `set` of genre tags (e.g., `{"action", "sci-fi", "thriller"}`). Using Python sets (instead of lists) here is deliberate — it makes genre comparison operations like intersection and union fast and simple.

**2. Similarity Scoring (`jaccard_similarity`)**
This is the mathematical heart of the system. **Jaccard similarity** measures how similar two sets are using the formula:

```
similarity = (shared items) / (total unique items combined)
```

For example, if a user likes `{action, thriller}` and a movie is tagged `{action, sci-fi, thriller}`, the shared genres are 2 (`action`, `thriller`) and the union is 3 total unique genres — giving a similarity score of 0.67 (67% match). This is a well-established technique used in real recommendation and search systems, not just a toy formula.

**3. Recommendation Logic (`recommend_movies`)**
This function loops through every movie, scores it against the user's chosen genres using the similarity function above, discards zero-score (completely irrelevant) movies, then **sorts the remaining movies by score in descending order** and returns the top N (default 5). This sort-and-rank step is the "recommendation" part — it's not just filtering, it's prioritizing.

**4. User Input Handling (`get_user_preferences`)**
Prompts the user to type genres separated by commas, then:
- Cleans the input (removes whitespace, converts to lowercase)
- Validates entries against the known genre list, silently separating valid from invalid genres
- Warns the user about any genres it didn't recognize, rather than failing silently or crashing

**5. Output Display (`display_recommendations`)**
Formats and prints the ranked results with a percentage match score and the genres that matched, so the user can see *why* something was recommended — an important transparency feature in real recommendation systems.

**6. Main Loop (`run_recommender`)**
Wraps everything in a `while True` loop, so the user can request multiple recommendations in one session without restarting the program, and exits cleanly when they choose not to continue.

## Why This Design Choice
Content-based filtering was chosen over other methods (like collaborative filtering) because it doesn't require any historical user data or other users to compare against — it works from a single user's stated preferences and item attributes alone, which makes it ideal for a small-scale demonstration project without a large backend dataset.
