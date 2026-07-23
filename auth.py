import streamlit as st
import pandas as pd

from db import check_connection


# ====================================

# LOGIN

# ====================================

def login():

    if "logged_in" not in st.session_state:

        st.session_state.logged_in=False

    if "role" not in st.session_state:

        st.session_state.role=""

    if "username" not in st.session_state:

        st.session_state.username=""


    if st.session_state.logged_in:

        return True


    st.markdown(
    "<h1 style='text-align:center;color:#0F4C81'>Tamil Virtual Academy</h1>",
    unsafe_allow_html=True)

    st.markdown("### Login")


    username=st.text_input("Username")

    password=st.text_input("Password",type="password")


    if st.button("Login",use_container_width=True):

        # ADMIN LOGIN

        if username.lower()=="admin" and password=="admin123":

            st.session_state.logged_in=True

            st.session_state.role="admin"

            st.session_state.username="admin"

            st.rerun()


        conn=check_connection()

        sql="""

        SELECT EmployeeName

        FROM Employees

        WHERE

        EmployeeName=?

        AND Status='Working'

        """

        df=pd.read_sql(sql,conn,params=[username])


        if len(df)>0 and password=="tva":

            st.session_state.logged_in=True

            st.session_state.role="employee"

            st.session_state.username=username

            st.rerun()

        else:

            st.error("Invalid Username or Password")


    return False


# ====================================

# LOGOUT

# ====================================

def logout():

    if st.sidebar.button("Logout"):

        st.session_state.clear()

        st.rerun()