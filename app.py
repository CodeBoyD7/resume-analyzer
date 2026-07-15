import streamlit as st
import fitz
import os

from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def extract_text(pdf):
    document = fitz.open(stream=pdf.read(), filetype="pdf")
    text = ""
    for page in document:
        text += page.get_text()
    return text

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:
    st.success("Resume uploaded successfully!")
    resume = extract_text(uploaded_file)

    with st.spinner("Analyzing Resume..."):
        prompt = f"""
        Analyze this resume.

        Return:

        1. ATS Score (/100)

        2. Skills Found

        3. Missing Skills

        4. Strengths

        5. Weaknesses

        6. Improvement Suggestions

        Resume:

        {resume}
        """
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

    st.write(response.text)
