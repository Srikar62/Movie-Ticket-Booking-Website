import streamlit as st
from db.db_connection import execute_query, fetch_data
from queries.sql_queries import INSERT_SCREEN, SELECT_THEATRES, SELECT_SCREENS

def screen_section():
    st.header("Screens")
    st.subheader("Add Screen")
    theatres = fetch_data(SELECT_THEATRES)
    theatre_id = st.selectbox("Theatre", [t['Theatre_id'] for t in theatres], format_func=lambda x: next(t['Theatre_name'] for t in theatres if t['Theatre_id']==x))
    screen_name = st.text_input("Screen Name")
    seats = st.number_input("Number of Seats", min_value=1, step=1)
    if st.button("Add Screen"):
        if screen_name and seats:
            execute_query(INSERT_SCREEN, (screen_name, seats, theatre_id))
            st.success("Screen added.")
    st.subheader("Screens List")
    for s in fetch_data(SELECT_SCREENS):
        st.write(f"{s['Screen_id']}: {s['Screen_name']} - {s['No_of_seats']} seats (Theatre {s['Theatre_id']})")
