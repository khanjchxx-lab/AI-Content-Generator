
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

import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(page_title="AI Content Generator", page_icon="✨")

st.title("✨ AI Content Generator")
st.write("Create content easily with AI!")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Please check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

topic = st.text_input("Enter your topic", key="topic_input")

content_type = st.selectbox(
    "Select Content Type",
    ["Blog Post", "YouTube Script", "Instagram Caption",
     "Facebook Post", "Product Description", "Article"]
)

if st.button("Generate Content", key="generate_button"):
    if topic.strip():
        prompt = f"""
        Write a high-quality {content_type}
        about this topic: {topic}.
        Use clear, engaging and professional language.
        """

        with st.spinner("AI is generating your content..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                st.subheader("Your Generated Content")
                st.write(response.text)

                st.download_button(
                    "Download Content",
                    response.text,
                    file_name="generated_content.txt"
                )

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a topic first.")
