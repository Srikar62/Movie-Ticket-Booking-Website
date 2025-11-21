import streamlit as st
from db.db_connection import execute_query, fetch_data
from queries.sql_queries import INSERT_CUSTOMER, SELECT_CUSTOMERS


def customer_section():
    st.header("Customer Management")
    
    # Register New Customer
    st.subheader("Register Customer")
    name = st.text_input("Customer Name")
    email = st.text_input("Email")
    if st.button("Register Customer"):
        if name and email:
            execute_query(INSERT_CUSTOMER, (name, email))
            st.success("Customer added.")
            st.rerun()
    
    # Display Customers List
    st.subheader("Customers List")
    customers = fetch_data(SELECT_CUSTOMERS)
    if customers:
        for c in customers:
            st.write(f"{c['Cust_id']}: {c['Name']} ({c['Email_id']})")
    else:
        st.info("No customers registered yet.")
    
    # Update Customer Email (Triggers the audit)
    st.subheader("Update Customer Email")
    if customers:
        update_cust_id = st.selectbox(
            "Select Customer to Update", 
            [c['Cust_id'] for c in customers],
            format_func=lambda x: next(f"{c['Name']} ({c['Email_id']})" for c in customers if c['Cust_id']==x),
            key="update_select"
        )
        new_email = st.text_input("New Email Address", key="update_email")
        
        if st.button("Update Email"):
            if new_email:
                success = execute_query(
                    "UPDATE Customer SET Email_id = %s WHERE Cust_id = %s",
                    (new_email, update_cust_id)
                )
                if success:
                    st.success(f"✅ Email updated successfully! Old email logged in audit table.")
                    st.rerun()
            else:
                st.warning("⚠️ Please enter a new email address.")
    
    # Delete Customer
    st.subheader("Delete Customer")
    if customers:
        delete_cust_id = st.selectbox(
            "Select Customer to Delete", 
            [c['Cust_id'] for c in customers],
            format_func=lambda x: next(f"{c['Name']} ({c['Email_id']})" for c in customers if c['Cust_id']==x),
            key="delete_select"
        )
        
        # Show warning about cascade delete
        st.warning("⚠️ **Warning:** Deleting a customer will also delete their mobile numbers and tickets (CASCADE DELETE).")
        
        # Confirmation checkbox
        confirm_delete = st.checkbox("I understand and want to proceed with deletion", key="confirm_delete")
        
        if st.button("Delete Customer", type="primary"):
            if confirm_delete:
                success = execute_query(
                    "DELETE FROM Customer WHERE Cust_id = %s",
                    (delete_cust_id,)
                )
                if success:
                    st.success(f"✅ Customer ID {delete_cust_id} deleted successfully!")
                    st.rerun()
            else:
                st.error("❌ Please check the confirmation box to proceed with deletion.")
    
    # View Audit Log (Show trigger results)
    st.subheader("Email Change Audit Log")
    audit_data = fetch_data("SELECT * FROM Customer_Audit ORDER BY Change_Timestamp DESC")
    if audit_data:
        st.write("**Recent Email Changes:**")
        for audit in audit_data:
            st.write(f"🔍 Customer ID {audit['Cust_id']}: Old Email = `{audit['Old_Email']}` (Changed at: {audit['Change_Timestamp']})")
    else:
        st.info("No email changes recorded yet.")
