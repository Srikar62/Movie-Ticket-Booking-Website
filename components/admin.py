import streamlit as st
from db.db_connection import execute_query, fetch_data
from queries.sql_queries import INSERT_ADMIN, SELECT_ADMINS

def admin_section():
    st.header("Admin Management")
    st.subheader("Add Admin")
    name = st.text_input("Admin Name")
    role = st.text_input("Admin Role")
    if st.button("Add Admin"):
        if name:
            execute_query(INSERT_ADMIN, (name, role))
            st.success("Admin added.")
    st.subheader("Admins List")
    for a in fetch_data(SELECT_ADMINS):
        st.write(f"{a['Admin_id']}: {a['Admin_name']} ({a['Admin_role']})")
