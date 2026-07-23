import streamlit as st
import pyodbc

# ==========================================
# SQL SERVER CONFIGURATION
# ==========================================

SERVER = r"tva18-05\SQLEXPRESS"
DATABASE = "etimetracklite1"
USERNAME = "sa"
PASSWORD = "admin@123"

# ==========================================
# DATABASE CONNECTION
# ==========================================

@st.cache_resource(show_spinner=False)
def get_connection():
    conn_str = (
        "DRIVER={SQL Server Native Client 11.0};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        f"UID={USERNAME};"
        f"PWD={PASSWORD};"
        "TrustServerCertificate=Yes;"
    )

    return pyodbc.connect(conn_str)


def get_cursor():
    conn = get_connection()
    return conn.cursor()


def reconnect():
    st.cache_resource.clear()
    return get_connection()


def check_connection():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        return conn

    except Exception:
        return reconnect()