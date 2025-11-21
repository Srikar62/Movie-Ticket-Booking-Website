import streamlit as st
from db.db_connection import execute_query, fetch_data
from queries.sql_queries import INSERT_THEATRE, SELECT_THEATRES

def theatre_section():
    st.header("Theatres")
    st.subheader("Add Theatre")
    name = st.text_input("Name")
    location = st.text_input("Location")
    city = st.text_input("City")
    if st.button("Add Theatre"):
        if name:
            execute_query(INSERT_THEATRE, (name, location, city))
            st.success("Theatre added.")
    st.subheader("Theatre List")
    for t in fetch_data(SELECT_THEATRES):
        st.write(f"{t['Theatre_id']}: {t['Theatre_name']} ({t['Location']}, {t['City']})")
