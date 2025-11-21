import streamlit as st
from components.website import website_section
from components.customer import customer_section
from components.mobile import mobile_section
from components.movie import movie_section
from components.theatre import theatre_section
from components.screen import screen_section
from components.show import show_section
from components.ticket import ticket_section

pages = {
    "Websites": website_section,
    "Customers": customer_section,
    "Mobile Numbers": mobile_section,
    "Movies": movie_section,
    "Theatres": theatre_section,
    "Screens": screen_section,
    "Shows": show_section,
    "Tickets": ticket_section,
}

def main():
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to:", list(pages.keys()))
    st.title("Movie Ticket Booking App")
    pages[page]()

if __name__ == "__main__":
    main()
