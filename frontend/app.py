import streamlit as st
import requests

# Backend URL
BASE_URL = "http://127.0.0.1:8000/query"

st.set_page_config(page_title="LangGraph + Gemini UI", layout="centered")
st.title("🌙 LangGraph + Gemini Project")

# Input box
query = st.text_input("Enter your query here:")

# Tool selection
tool = st.radio(
    "Choose a tool:",
    ["General", "Weather", "News", "Dictionary"]
)

# Submit button
if st.button("Submit"):
    if not query.strip():
        st.warning("Please enter a query first!")
    else:
        st.info("Fetching answer... ⏳")
        try:
            tool_endpoint = tool.lower()
            response = requests.post(
                f"{BASE_URL}/{tool_endpoint}",
                json={"query": query}
            )
            result = response.json().get("result", "No response")

            st.success("✅ Response:")
            st.write(result)

        except Exception as e:
            st.error(f"Error: {e}")
