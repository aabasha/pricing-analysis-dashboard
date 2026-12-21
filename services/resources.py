import streamlit as st
from database.connection import create_database_engine
from database.repository import get_all_shipments


@st.cache_resource
def get_database_engine():
    # print("Creating a new database Engine...")
    return create_database_engine()


@st.cache_data(ttl=60)
def load_shipments():
    engine = get_database_engine()
    # print("Executing database query....")
    return get_all_shipments(engine)
