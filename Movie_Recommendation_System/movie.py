import streamlit as st
import pickle
import pandas as pd

#Function which recommends movies.
def recommend(movie):
    try:
        m_idx = movies[movies['title']==movie].index[0]
        dist = similarity[m_idx]
        m_list = sorted(list(enumerate(dist)),reverse=True,key = lambda x:x[1])[1:6]
        
        recommended_movies = []
        for i in m_list:
          movie_id = i[0]
          #fetch poster from API
          recommended_movies.append(movies.iloc[i[0]].title)
    except IndexError:
      print(movie,"Not Found")
    return recommended_movies

#loading the variables and data from the backend notebook.
movies_dict = pickle.load(open('movie_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl','rb'))

#front-end part
st.title('Movie Recommendation System')
selected_movie = st.selectbox(
    "Which movie is your Favourite..?",
    movies['title'].values,
)

# st.write("You selected:", selected_movie)
if st.button('Recommend'):
    recommendations  = recommend(selected_movie)
    for i in recommendations:
       st.write(i)