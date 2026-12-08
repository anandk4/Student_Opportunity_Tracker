import streamlit as st

st.title("AI Learning Companion")
st.write("A simple Python web application")

topic = st.text_input("Enter an AI topic")
level = st.selectbox(
    "Choose your level",
    ["Beginner", "Intermediate", "Advanced"]
)

if st.button("Create learning prompt"):
    if topic.strip():
        st.success(f"Prepare a {level.lower()} guide to {topic}.")
    else:
        st.warning("Please enter a topic.")
