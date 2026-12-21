import streamlit as st
from database.connection import create_database_engine


@st.cache_resource
def get_database_engine():
    # print("Creating a new database Engine...")
    return create_database_engine()
