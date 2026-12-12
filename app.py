
import streamlit as st

st.set_page_config(page_title="AI Content Generator")

st.title("🤖 AI Content Generator")

st.write("Create content easily with AI!")

topic = st.text_input("Enter your topic")

content_type = st.selectbox(
    "Select Content Type",
    ["Blog Post", "YouTube Script", "Instagram Caption"]
)

if st.button("Generate Content"):
    if topic:
        st.success("Your content request is ready!")
        st.write("Topic:", topic)
        st.write("Content Type:", content_type)
    else:
        st.warning("Please enter a topic.")
