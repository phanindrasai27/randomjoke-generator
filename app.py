import streamlit as st

from joke_client import fetch_joke

# Set page title and style
st.set_page_config(page_title="Random Joke Generator", layout="wide", page_icon=":joy:")

# Set background color and text color
page_bg = """
<style>
body {
background-color: #FFD700;
color: #333333;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# Set title and header style
st.title("Random Joke Generator")
st.markdown("---")

# The button comes before the fetch: a click reruns the script, and the single
# run that follows fetches one new joke. It stays on screen when the fetch fails.
st.button("Another joke")

# Fetch a random joke from an API
try:
    joke_data = fetch_joke()
except Exception as error:
    st.error(f"Could not load a joke: {error}")
    st.stop()

# Display the joke as text, not as HTML from the API
st.write(f"**Category:** {joke_data['type']}")
st.subheader(joke_data["setup"])
st.markdown(f"**Punchline:** {joke_data['punchline']}")
