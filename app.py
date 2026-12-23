import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sydney Airbnb price estimator")


@st.cache_resource
def load():
    bundle = joblib.load("app/model.joblib")
    centres = pd.read_csv("app/area_centres.csv", index_col=0)
    return bundle["model"], bundle["columns"], centres


model, columns, centres = load()

st.title("Sydney Airbnb price estimator")
st.write(
    "Estimate the nightly price (AUD) of a Sydney listing. Built from a random "
    "forest trained on Inside Airbnb data (16 September 2026). The model is "
    "typically off by about $110, so treat the result as a rough guide."
)

area = st.selectbox("Area (council)", sorted(centres.index))
room_type = st.selectbox(
    "Room type", ["Entire home/apt", "Private room", "Shared room", "Hotel room"])
guests = st.slider("Guests", 1, 16, 2)
bedrooms = st.slider("Bedrooms", 0, 10, 1)
bathrooms = st.slider("Bathrooms", 0.0, 6.0, 1.0, step=0.5)
shared_bath = st.checkbox("Shared bathroom")
amenities = st.slider("Number of amenities", 0, 100, 40)
reviews = st.number_input("Number of reviews", min_value=0, value=20)
rating = st.slider("Review rating", 1.0, 5.0, 4.8, step=0.1)

row = pd.DataFrame([{
    "room_type": room_type,
    "neighbourhood_cleansed": area,
    "accommodates": guests,
    "bedrooms": bedrooms,
    "number_of_reviews": reviews,
    "bathrooms": bathrooms,
    "shared_bath": int(shared_bath),
    "latitude": centres.loc[area, "latitude"],
    "longitude": centres.loc[area, "longitude"],
    "n_amenities": amenities,
    "review_scores_rating": rating,
    "rating_missing": 0,
}])

X = pd.get_dummies(row).reindex(columns=columns, fill_value=0).astype(float)
price = model.predict(X)[0]

st.metric("Estimated price per night", f"${price:,.0f}")
st.caption(
    "The location is the middle of the chosen area, not an exact address. "
    "Prices are asking prices, not what guests actually paid."
)
