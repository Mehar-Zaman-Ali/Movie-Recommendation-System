# 🎬 Movie Recommendation System

This project is a Movie Recommendation System built using collaborative filtering and content-based search. It uses user ratings and movie metadata to recommend similar movies.

## 📌 Features

- **Content-Based Search**: Uses TF-IDF vectorization on movie titles and cosine similarity to find similar movies.
- **Collaborative Filtering**: Identifies similar users based on ratings and recommends movies they enjoyed.
- **Interactive Search Widget**: Allows typing a movie name to get live recommendations.
- **Data Handling**: Works with MovieLens-style datasets (`movies.csv` and `ratings.csv`).

## 📂 Dataset

- `movies.csv`: Contains movie details including `movieId`, `title`, and `genres`.
- `ratings.csv`: Contains user ratings (`userId`, `movieId`, `rating`, `timestamp`).

## 🛠️ Tech Stack

- **Language**: Python
- **Libraries**:
  - Pandas
  - NumPy
  - Scikit-learn
  - ipywidgets
  - re (Regex)

## 📊 How It Works

1. **Data Preprocessing**
   - Cleans movie titles using regex.
   - Vectorizes cleaned titles using `TfidfVectorizer` with n-grams.
   
2. **Content-Based Search**
   - Computes cosine similarity between query movie and dataset.
   
3. **Collaborative Filtering**
   - Finds users who liked a given movie.
   - Recommends movies highly rated by similar users.

4. **Interactive Widget**
   - Uses `ipywidgets` for a dynamic search experience in Jupyter Notebook.

## ▶️ How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
