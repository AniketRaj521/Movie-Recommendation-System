import streamlit as st
import pickle
import requests

# ==========================
# TMDB API KEY
# ==========================
API_KEY = "6ac317b52e1bb56b9c29eebedc3b61f2"

# ==========================
# Page Config
# ==========================
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# ==========================
# Custom CSS
# ==========================
st.markdown("""
<style>
.main{
    background-color:#0f172a;
}
h1{
    color:white;
    text-align:center;
}
.stButton>button{
    background-color:#ff4b4b;
    color:white;
    border-radius:10px;
    width:100%;
    height:50px;
    font-size:18px;
}
</style>
""", unsafe_allow_html=True)

# ==========================
# Load Files
# ==========================
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer

movies = pickle.load(open("movies.pkl","rb"))

cv = CountVectorizer(max_features=5000, stop_words="english")
vectors = cv.fit_transform(movies["tags"]).toarray()

similarity = cosine_similarity(vectors)

# ==========================
# Fetch Poster
# ==========================
def fetch_poster(movie_id):

    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return "https://via.placeholder.com/500x750?text=Poster+Not+Available"

        data = response.json()

        if data.get("poster_path"):
            return "https://image.tmdb.org/t/p/w500" + data["poster_path"]
        else:
            return "https://via.placeholder.com/500x750?text=Poster+Not+Available"

    except:
        return "https://via.placeholder.com/500x750?text=Connection+Error"

# ==========================
# Recommendation Function
# ==========================
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movie_list:

        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(
            movies.iloc[i[0]].title
        )

        recommended_posters.append(
            fetch_poster(movie_id)
        )

    return recommended_movies, recommended_posters

# ==========================
# Title
# ==========================
st.title("🎬 Movie Recommendation System")

st.write(
    "Discover movies similar to your favourite movie using AI."
)

# ==========================
# Dropdown
# ==========================
movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Search or Select a Movie",
    movie_list
)

# ==========================
# Recommend Button
# ==========================
if st.button("🎥 Recommend Movies"):

    names, posters = recommend(selected_movie)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.image(posters[0])
        st.write(names[0])

    with col2:
        st.image(posters[1])
        st.write(names[1])

    with col3:
        st.image(posters[2])
        st.write(names[2])

    with col4:
        st.image(posters[3])
        st.write(names[3])

    with col5:
        st.image(posters[4])
        st.write(names[4])