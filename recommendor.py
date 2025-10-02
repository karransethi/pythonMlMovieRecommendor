import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer

from pathlib import Path
DATA_PATH = Path(__file__).resolve().parent / "data" / "interim" / "df.pkl"

with open(DATA_PATH, "rb") as f:
    new_df = pickle.load(f)
    
cv = CountVectorizer(stop_words='english', max_features=5000)

vector = cv.fit_transform(new_df["tags"]).toarray()

distance = cosine_similarity(vector)
    
    
def getMovies(movie):
    index = new_df[new_df.title == movie].index[0]
    mv = distance[int(index)]
    st = sorted(list(enumerate(mv)), key=lambda x:x[1], reverse=True)[1:6]
    movieList = []
    for i in st:
        movieList.append(new_df.iloc[i[0]].title)

    return movieList
def get_all_titles():
    return new_df["title"].values