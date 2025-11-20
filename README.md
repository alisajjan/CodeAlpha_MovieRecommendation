# CodeAlpha — Movie Recommendation System  
### Intern: *Ali Sajjan*

## 📌 Project Overview  
This project is created for the **CodeAlpha Artificial Intelligence Internship — Task 3**.  
It is a simple and effective **Movie Recommendation System** based on content similarity.

It recommends movies using:
✔ Movie genres  
✔ Count Vectorizer  
✔ Cosine Similarity  

This method is lightweight, fast, and perfect for beginners.

---

## 🚀 Technologies Used  
- Python  
- Pandas  
- Scikit-learn  
- VS Code  

---

## 🛠️ Features  
✔ Suggests similar movies based on genres  
✔ Uses cosine similarity for recommendations  
✔ No model training is required  
✔ Very fast and simple  

---

## 📎 Installation

Install required libraries:

pip install pandas scikit-learn

cpp
Copy code

Run the program using:

python recommend.py

yaml
Copy code

---

## 🧠 Code Snippet

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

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

cv = CountVectorizer()
count_matrix = cv.fit_transform(df['genre'])

similarity_scores = cosine_similarity(count_matrix)

def recommend_movie(movie_title):
if movie_title not in df['title'].values:
return "Movie not found. Try again."

python
Copy code
movie_index = df[df['title'] == movie_title].index[0]
scores = list(enumerate(similarity_scores[movie_index]))
sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:4]

print("\nTop 3 Recommended Movies:\n")
for i in sorted_scores:
    print(df.iloc[i[0]]['title'])
yaml
Copy code

---

## 🎯 Example Output

=== Movie Recommendation System ===
Available movies:

Avengers: Endgame

Iron Man

Thor

Captain America: Civil War

The Dark Knight

Batman Begins

Superman Returns

Enter a movie name: Iron Man

Top 3 Recommended Movies:
Superman Returns
Avengers: Endgame
Thor

yaml
Copy code

---

## 🎥 Demo Video  
(Will be added after recording)

---

## 🏅 Internship Task  
This project fulfills **Task 3 — Movie Recommendation System** for the CodeAlpha AI Internship.

---

## 📬 Contact  
GitHub: https://github.com/alisajjan  

---

## ✔️ Submission Status  
✅ Source code uploaded  
⬜ Demo video pending  
⬜ LinkedIn post pending  
