import mysql.connector
from mysql.connector import Error
import streamlit as st

db_config = {
    'host': 'localhost',
    'user': 'root',           # Set as needed
    'password': 'enter your password to workbench',
    'database': 'MovieTicketDB'
}

def get_connection():
    try:
        conn = mysql.connector.connect(**db_config)
        return conn if conn.is_connected() else None
    except Error as e:
        st.error(f"DB connection error: {e}")
        return None

def execute_query(sql, params=None):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(sql, params or ())
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            st.error(f"Query error: {e}")
    return False

def fetch_data(sql, params=None):
    conn = get_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql, params or ())
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    return []
