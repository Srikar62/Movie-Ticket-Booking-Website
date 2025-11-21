import streamlit as st
from db.db_connection import execute_query, fetch_data
from queries.sql_queries import INSERT_MOBILE, SELECT_CUSTOMERS, SELECT_MOBILES


def mobile_section():
    st.header("Mobile Numbers Management")
    
    # Add Mobile Number
    st.subheader("Add Mobile Number")
    customers = fetch_data(SELECT_CUSTOMERS)
    
    if not customers:
        st.warning("⚠️ No customers found. Please add customers first.")
        return
    
    cust_id = st.selectbox(
        "Select Customer", 
        [c['Cust_id'] for c in customers], 
        format_func=lambda x: next(f"{c['Name']} ({c['Email_id']})" for c in customers if c['Cust_id']==x),
        key="add_mobile_customer"
    )
    
    num = st.text_input("Mobile Number (10 digits)", max_chars=15)
    
    if st.button("Add Mobile Number"):
        if num:
            # Basic validation
            if len(num) < 10:
                st.error("❌ Mobile number must be at least 10 digits.")
            else:
                success = execute_query(INSERT_MOBILE, (cust_id, num))
                if success:
                    st.success(f"✅ Mobile number added for Customer ID {cust_id}!")
                    st.rerun()
        else:
            st.warning("⚠️ Please enter a mobile number.")
    
    # Display Mobile Numbers with Customer Names
    st.subheader("Mobile Numbers List")
    mobiles = fetch_data("""
        SELECT m.Cust_id, m.Mobile_number, c.Name, c.Email_id
        FROM Mobile_no m
        JOIN Customer c ON m.Cust_id = c.Cust_id
        ORDER BY c.Name, m.Mobile_number
    """)
    
    if mobiles:
        for m in mobiles:
            st.write(f"📱 {m['Name']} (ID: {m['Cust_id']}): **{m['Mobile_number']}**")
    else:
        st.info("No mobile numbers added yet.")
    
    # Delete Mobile Number
    st.subheader("Delete Mobile Number")
    
    if mobiles:
        # Create a readable format for the dropdown
        delete_options = {
            f"{m['Name']} - {m['Mobile_number']}": (m['Cust_id'], m['Mobile_number']) 
            for m in mobiles
        }
        
        selected_display = st.selectbox(
            "Select Mobile Number to Delete",
            list(delete_options.keys()),
            key="delete_mobile"
        )
        
        selected_cust_id, selected_number = delete_options[selected_display]
        
        if st.button("Delete Mobile Number", type="primary"):
            success = execute_query(
                "DELETE FROM Mobile_no WHERE Cust_id = %s AND Mobile_number = %s",
                (selected_cust_id, selected_number)
            )
            if success:
                st.success(f"✅ Mobile number {selected_number} deleted successfully!")
                st.rerun()
