import streamlit as st

from data import products
from prompts import recommendation_prompt
from recommender import get_recommendations

st.set_page_config(
    page_title="AI Recommendation System",
    page_icon="🤖"
)

st.title("🤖 Industry-Oriented AI Recommendation System")

user_query = st.text_area(
    "Enter your requirements"
)

if st.button("Get Recommendations"):

    if user_query.strip() == "":
        st.warning("Please enter your requirements.")
    else:

        product_list = ""

        for product in products:

            product_list += f"""
Name: {product['name']}
Price: {product['price']}
Category: {product['category']}
Features: {product['features']}

"""

        final_prompt = recommendation_prompt.format(
            user_query=user_query,
            product_list=product_list
        )

        try:

            result = get_recommendations(final_prompt)

            st.subheader("Recommended Products")

            st.write(result)

        except Exception as e:

            st.error(f"Error: {e}")