from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent
RAW_DATA = PROJECT_ROOT / "data" / "Raw" / "swiggy.csv"
CLEAN_DATA = PROJECT_ROOT / "data" / "swiggy_clean.csv"


st.set_page_config(page_title="Swiggy Restaurant Explorer", page_icon="🍽️", layout="wide")


def get_rating_category(rating):
    if pd.isna(rating):
        return "Unknown"
    if rating >= 4.5:
        return "Excellent"
    if rating >= 4.0:
        return "Very Good"
    if rating >= 3.5:
        return "Good"
    if rating >= 3.0:
        return "Average"
    return "Below Average"


def get_price_category(cost):
    if pd.isna(cost):
        return "Unknown"
    if cost < 300:
        return "Budget"
    if cost <= 600:
        return "Mid-Range"
    if cost <= 1000:
        return "Premium"
    return "Luxury"


@st.cache_data
def load_data():
    source = CLEAN_DATA if CLEAN_DATA.exists() else RAW_DATA
    restaurants = pd.read_csv(source)
    restaurants.columns = restaurants.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)
    for column in restaurants.select_dtypes(include="object").columns:
        restaurants[column] = restaurants[column].astype(str).str.strip()
    restaurants["rating"] = pd.to_numeric(restaurants["rating"].replace(["--", "Too Few Ratings", "", "nan"], pd.NA), errors="coerce")
    restaurants["rating_count"] = pd.to_numeric(
        restaurants["rating_count"].astype(str).str.replace(",", "", regex=False).str.extract(r"(\d+(?:\.\d+)?)")[0],
        errors="coerce",
    )
    restaurants["cost"] = pd.to_numeric(
        restaurants["cost"].astype(str).str.replace("₹", "", regex=False).str.replace(",", "", regex=False).str.strip(),
        errors="coerce",
    )
    restaurants["rating_category"] = restaurants["rating"].apply(get_rating_category)
    restaurants["price_category"] = restaurants["cost"].apply(get_price_category)
    restaurants["cuisine"] = restaurants["cuisine"].replace("nan", "Unknown")
    return restaurants.drop_duplicates(), source.name


restaurants, source_name = load_data()

st.title("Swiggy Restaurant Explorer")
st.caption("Explore restaurant ratings, pricing, cities, cuisines, and value for money.")

with st.sidebar:
    st.header("Filters")
    selected_cities = st.multiselect("Cities", sorted(restaurants["city"].dropna().unique()))
    available_cuisines = sorted(restaurants["cuisine"].dropna().str.split(",").explode().str.strip().unique())
    selected_cuisines = st.multiselect("Cuisines", available_cuisines)
    minimum_rating = st.slider("Minimum rating", 0.0, 5.0, 0.0, 0.1)
    maximum_cost = int(restaurants["cost"].dropna().max()) if restaurants["cost"].notna().any() else 2000
    default_cost = max(100, min(1000, maximum_cost))
    cost_limit = st.slider("Maximum average cost (₹)", 100, max(100, maximum_cost), default_cost, 50)
    include_unrated = st.checkbox("Include unrated restaurants", value=True)

filtered = restaurants.copy()
if selected_cities:
    filtered = filtered[filtered["city"].isin(selected_cities)]
if selected_cuisines:
    cuisine_matches = filtered["cuisine"].str.split(",").apply(lambda values: bool(set(selected_cuisines) & {value.strip() for value in values}))
    filtered = filtered[cuisine_matches]
filtered = filtered[filtered["cost"].isna() | (filtered["cost"] <= cost_limit)]
if not include_unrated:
    filtered = filtered[filtered["rating"].notna()]
filtered = filtered[filtered["rating"].isna() | (filtered["rating"] >= minimum_rating)]

metric_columns = st.columns(4)
metric_columns[0].metric("Restaurants", f"{filtered['id'].nunique():,}")
metric_columns[1].metric("Cities", f"{filtered['city'].nunique():,}")
metric_columns[2].metric("Average rating", f"{filtered['rating'].mean():.2f}" if filtered["rating"].notna().any() else "N/A")
metric_columns[3].metric("Average cost", f"₹{filtered['cost'].mean():,.0f}" if filtered["cost"].notna().any() else "N/A")

if filtered.empty:
    st.warning("No restaurants match the selected filters.")
    st.stop()

city_counts = filtered.groupby("city", as_index=False).agg(restaurants=("id", "nunique"), average_rating=("rating", "mean"), average_cost=("cost", "mean")).sort_values("restaurants", ascending=False).head(15)
cuisine_data = filtered.assign(cuisine=filtered["cuisine"].str.split(",")).explode("cuisine")
cuisine_data["cuisine"] = cuisine_data["cuisine"].str.strip()
cuisine_summary = cuisine_data.groupby("cuisine", as_index=False).agg(restaurants=("id", "nunique"), average_rating=("rating", "mean"), average_cost=("cost", "mean")).sort_values("restaurants", ascending=False).head(15)

tab_overview, tab_cities, tab_cuisines, tab_restaurants = st.tabs(["Overview", "Cities", "Cuisines", "Restaurants"])

with tab_overview:
    left, right = st.columns(2)
    with left:
        rating_counts = filtered["rating_category"].value_counts().rename_axis("category").reset_index(name="restaurants")
        st.plotly_chart(px.bar(rating_counts, x="category", y="restaurants", color="category", title="Rating categories"), use_container_width=True)
    with right:
        price_counts = filtered["price_category"].value_counts().rename_axis("category").reset_index(name="restaurants")
        st.plotly_chart(px.pie(price_counts, names="category", values="restaurants", title="Price categories"), use_container_width=True)
    st.plotly_chart(px.scatter(filtered.dropna(subset=["rating", "cost"]), x="cost", y="rating", hover_name="name", color="price_category", title="Rating versus average cost"), use_container_width=True)

with tab_cities:
    left, right = st.columns(2)
    with left:
        st.plotly_chart(px.bar(city_counts.sort_values("restaurants"), x="restaurants", y="city", orientation="h", title="Top cities by restaurant count"), use_container_width=True)
    with right:
        st.plotly_chart(px.scatter(city_counts, x="average_cost", y="average_rating", size="restaurants", hover_name="city", title="City rating versus cost"), use_container_width=True)
    st.dataframe(city_counts, use_container_width=True, hide_index=True)

with tab_cuisines:
    st.plotly_chart(px.bar(cuisine_summary.sort_values("restaurants"), x="restaurants", y="cuisine", orientation="h", title="Top cuisines"), use_container_width=True)
    st.plotly_chart(px.scatter(cuisine_summary, x="average_cost", y="average_rating", size="restaurants", hover_name="cuisine", title="Cuisine rating versus cost"), use_container_width=True)
    st.dataframe(cuisine_summary, use_container_width=True, hide_index=True)

with tab_restaurants:
    search = st.text_input("Search restaurant names")
    restaurant_view = filtered.copy()
    if search:
        restaurant_view = restaurant_view[restaurant_view["name"].str.contains(search, case=False, na=False)]
    columns = ["name", "city", "rating", "rating_count", "cost", "cuisine", "rating_category", "price_category"]
    st.dataframe(restaurant_view[columns].sort_values(["rating", "rating_count"], ascending=False, na_position="last"), use_container_width=True, hide_index=True)

st.caption(f"Loaded {source_name}. Data is exploratory and reflects the source dataset's coverage and quality.")