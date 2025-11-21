import streamlit as st
from db.db_connection import get_connection, fetch_data
from queries.sql_queries import INSERT_SHOW, SELECT_MOVIES, SELECT_THEATRES, SELECT_WEBSITES, SELECT_SHOWS

def show_section():
    st.header("Shows")
    st.subheader("Add Show")
    movies = fetch_data(SELECT_MOVIES)
    theatres = fetch_data(SELECT_THEATRES)
    websites = fetch_data(SELECT_WEBSITES)
    movie_id = st.selectbox("Movie", [m['Movie_id'] for m in movies], format_func=lambda x: next(m['Movie_title'] for m in movies if m['Movie_id']==x))
    theatre_id = st.selectbox("Theatre", [t['Theatre_id'] for t in theatres], format_func=lambda x: next(t['Theatre_name'] for t in theatres if t['Theatre_id']==x))
    website_url = st.selectbox("Website", [w['Website_url'] for w in websites])
    show_date = st.date_input("Show Date")
    show_time = st.time_input("Show Time")
    language = st.text_input("Language")
    if st.button("Add Show"):
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.callproc('sp_AddNewShow', [str(show_date), str(show_time), language, movie_id, theatre_id, website_url])
            conn.commit()
            cursor.close()
            conn.close()
            st.success("Show added.")
    st.subheader("Shows List")
    for ms in fetch_data(SELECT_SHOWS):
        st.write(f"{ms['Show_id']}: {ms['Movie_title']} at {ms['Theatre_name']} ({ms['Show_date']} {ms['Show_starttime']}, {ms['Language']}) Website: {ms['Website_name']}")
