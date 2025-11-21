import streamlit as st
from db.db_connection import execute_query, fetch_data
from queries.sql_queries import INSERT_MOVIE, SELECT_MOVIES

def movie_section():
    st.header("Movies")
    st.subheader("Add Movie")
    title = st.text_input("Title")
    desc = st.text_area("Description")
    if st.button("Add Movie"):
        if title:
            execute_query(INSERT_MOVIE, (title, desc))
            st.success("Movie added.")
    st.subheader("Movie List")
    for m in fetch_data(SELECT_MOVIES):
        st.write(f"{m['Movie_id']}: {m['Movie_title']} - {m['Movie_description']}")
