import streamlit as st
from db.db_connection import execute_query, fetch_data, get_connection
from mysql.connector import Error
from queries.sql_queries import INSERT_TICKET, SELECT_CUSTOMERS, SELECT_SHOWS, SELECT_TICKETS, SHOW_REVENUE


def show_booked_seats(show_id):
    """Display already booked seats for a show"""
    booked = fetch_data("SELECT Seat_no FROM Tickets WHERE Show_id = %s ORDER BY Seat_no", (show_id,))
    if booked:
        seats = ", ".join([s['Seat_no'] for s in booked])
        st.info(f"🚫 Already booked seats: {seats}")
    else:
        st.success("✅ No seats booked yet for this show")


def ticket_section():
    st.header("Ticket Booking")
    st.subheader("Book a Ticket")
    
    customers = fetch_data(SELECT_CUSTOMERS)
    shows = fetch_data(SELECT_SHOWS)
    
    # Check if data exists
    if not customers:
        st.warning("No customers found. Please add customers first.")
        return
    if not shows:
        st.warning("No shows available. Please add shows first.")
        return
    
    cust_id = st.selectbox("Customer", [c['Cust_id'] for c in customers], 
                          format_func=lambda x: next(c['Name'] for c in customers if c['Cust_id']==x))
    show_id = st.selectbox("Show", [s['Show_id'] for s in shows], 
                          format_func=lambda x: next(f"{s['Movie_title']} ({s['Show_date']} {s['Show_starttime']})" for s in shows if s['Show_id']==x))
    
    # Show already booked seats for selected show
    show_booked_seats(show_id)
    
    seat = st.text_input("Seat Number (e.g., A10)")
    price = st.number_input("Price", min_value=0.0, step=0.5)
    
    if st.button("Book Ticket"):
        if seat and price > 0:
            # Custom error handling for the trigger
            conn = get_connection()
            if conn:
                cursor = conn.cursor()
                try:
                    cursor.execute(INSERT_TICKET, (cust_id, seat, price, show_id))
                    conn.commit()
                    st.success(f"✅ Ticket booked successfully! Seat {seat} for Show {show_id}")
                    st.rerun()  # Refresh to show updated booked seats
                except Error as e:
                    # Check if it's the seat availability error from our trigger
                    if e.errno == 1644:  # User-defined error from SIGNAL
                        st.error(f"❌ {e.msg}")
                    else:
                        st.error(f"❌ Database error: {e}")
                finally:
                    cursor.close()
                    conn.close()
        else:
            st.warning("⚠️ Please enter seat number and price.")
    
    st.subheader("Tickets List")
    tickets = fetch_data(SELECT_TICKETS)
    if tickets:
        for t in tickets:
            st.write(f"🎫 Ticket #{t['Ticket_id']} | Customer ID: {t['Cust_id']} | Show: {t['Show_id']} | Seat: {t['Seat_no']} | Price: ₹{t['Price']}")
    else:
        st.info("No tickets booked yet.")

    st.subheader("Show Revenue")
    revenue_show_id = st.selectbox("Select Show for Revenue", [s['Show_id'] for s in shows], key="revenue_show")
    if revenue_show_id:
        revenue_data = fetch_data(SHOW_REVENUE, (revenue_show_id,))
        if revenue_data:
            st.write(f"💰 Total Revenue for Show {revenue_show_id}: ₹{revenue_data[0]['Revenue']:.2f}")
