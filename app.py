import streamlit as st
from recommendor import getMovies, get_all_titles


st.title("Recommend Movies")

options = get_all_titles()
movie = st.selectbox("Movie", options)

if st.button("Recommend"):
    recoms = getMovies(movie)
    if recoms:
        st.subheader("Top 5 recommendation")
        for i in recoms:
            st.write(i)
    else:
        st.write("Sorry love, No movies for you!")