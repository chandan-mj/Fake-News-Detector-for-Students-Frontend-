import streamlit as st
import requests

API_URL = "https://fake-news-detector-for-students.onrender.com/api/analyze"

st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="centered"
)

st.title("📰 Fake News Detector for Students")
st.write(
    "Paste a news article or social media post below to check "
    "whether it is **fake or reliable**."
)

news_text = st.text_area(
    "📝 News Content",
    height=220,
    placeholder="Example: Breaking shocking viral news you won't believe this..."
)

if st.button("🔍 Analyze News"):
    if not news_text.strip():
        st.warning("Please enter some news content.")
    else:
        with st.spinner("Analyzing credibility..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"content": news_text},
                    timeout=20
                )

                if response.status_code == 200:
                    result = response.json()
                    st.success(result["label"])
                    st.info(f"Confidence: {result['confidence']}")
                    st.write("🧠 Reason:", result["reason"])
                else:
                    st.error("Server error. Please try again.")

            except requests.exceptions.RequestException:
                st.error("Backend is not reachable. Please try again later.")

st.markdown("---")
st.caption("Deployed using Streamlit Cloud | Backend: FastAPI on Render")
