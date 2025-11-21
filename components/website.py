import streamlit as st
from db.db_connection import execute_query, fetch_data
from queries.sql_queries import INSERT_WEBSITE, SELECT_WEBSITES

def website_section():
    st.header("Websites")
    st.subheader("Add Website")
    name = st.text_input("Website Name")
    url = st.text_input("Website URL")
    phone = st.text_input("Contact Number")
    
    # Removed admin dropdown - using default Admin_id = 1
    default_admin_id = 1
    
    if st.button("Add Website"):
        if name and url:
            execute_query(INSERT_WEBSITE, (name, url, phone, default_admin_id))
            st.success("Website added.")
        else:
            st.warning("Please fill in Website Name and URL.")
    
    st.subheader("Website List")
    for w in fetch_data(SELECT_WEBSITES):
        st.write(f"{w['Website_url']}: {w['Website_name']} (Admin {w['Admin_id']})")
