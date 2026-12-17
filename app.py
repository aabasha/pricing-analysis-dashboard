import streamlit

streamlit.title("Pricing Analysis Dashboard")

streamlit.write("Welcome to our pricing analysis application")

streamlit.subheader("Business Overview")

streamlit.metric(
    label="Total Revenue",
    value="125.00",
    delta="12%",
)

streamlit.metric(
    label="Total Shipment",
    value="8,450",
    delta="350",
)

streamlit.divider()

streamlit.subheader("Shipment Filter")

country = streamlit.selectbox(
    "Select Country",
    ["All", "UK", "Germany", "France", "USA"]
)

min_weight = streamlit.slider(
    "Minimum Shipment Weight (KG)",
    min_value=0,
    max_value=50,
    value=5
)

streamlit.write("Selected Country:", country)
streamlit.write("Minimum Weight", min_weight, "KG")
