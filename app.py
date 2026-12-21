import streamlit as st

# Configure application
st.set_page_config(
    page_title="Pricing Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# Define application pages
pages = {
    "Dashboard": [
        st.Page(
            "app_pages/overview.py",
            title="Overview",
            icon=":material/dashboard:"
        ),
        st.Page(
            "app_pages/shipment_analysis.py",
            title="Shipment Analysis",
            icon=":material/local_shipping:"
        ),
    ],
    "Pricing": [
        st.Page(
            "app_pages/pricing_scenarios.py",
            title="Pricing Scenarios",
            icon=":material/analytics:"
        ),
    ],
    "Administration": [
        st.Page(
            "app_pages/data_management.py",
            title="Data Management",
            icon=":material/database:"
        ),
    ],
}

# Initialize navigation
page = st.navigation(pages)

# Execute selected page
page.run()
