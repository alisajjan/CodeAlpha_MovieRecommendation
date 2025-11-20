import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample movie dataset
data = {
    'title': [
        'Avengers: Endgame', 
        'Iron Man', 
        'Thor', 
        'Captain America: Civil War',
        'The Dark Knight',
        'Batman Begins',
        'Superman Returns'
    ],
    'genre': [
        'Action Adventure Sci-Fi',
        'Action Sci-Fi',
        'Action Fantasy',
        'Action Adventure',
        'Action Crime Drama',
        'Action Crime',
        'Action Sci-Fi'
    ]
}

df = pd.DataFrame(data)

# Vectorize the genre text
cv = CountVectorizer()
count_matrix = cv.fit_transform(df['genre'])

# Compute cosine similarity
similarity_scores = cosine_similarity(count_matrix)

# Recommendation function
def recommend_movie(movie_title):
    if movie_title not in df['title'].values:
        return "Movie not found. Try again."

    movie_index = df[df['title'] == movie_title].index[0]
    scores = list(enumerate(similarity_scores[movie_index]))
    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:4]

    print("\nTop 3 Recommended Movies:\n")
    for i in sorted_scores:
        print(df.iloc[i[0]]['title'])

print("=== Movie Recommendation System ===")
print("Available movies:")
for m in df['title']:
    print("-", m)

while True:
    user_movie = input("\nEnter a movie name (or type exit): ")
    
    if user_movie.lower() == "exit":
        print("Goodbye!")
        break
    
    recommend_movie(user_movie)
