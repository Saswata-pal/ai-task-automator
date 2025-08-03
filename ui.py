import streamlit as st
from utils import fetch_google_content, summarize_text_with_gpt, format_notes
from slides_generator import generate_ppt
import os

# Apply custom CSS
st.markdown("""
    <style>
    body { background-color: #361234 !important; }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .stApp {
        background: linear-gradient(135deg, #4B8BBE 0%, #94011c 100%);
    }
    .stTextInput>div>div>input {
        background-color: #fffdfc;
        color: #222;
        font-size: 18px;
        font-weight: 500;
        padding: 0.75em 1em;
        border: 2px solid #FFB703;
        border-radius: 8px;
        transition: all 0.3s ease-in-out;
        box-shadow: 0 0 6px rgba(255, 183, 3, 0.3);
    }
    .stTextInput>div>div>input:focus {
        animation: fadeIn 0.8s ease;
        border: 2px solid #4B8BBE;
        box-shadow: 0 0 10px rgba(75, 139, 190, 0.5);
        outline: none;
    }
    .stButton button {
        background-color: #4B8BBE;
        color: white;
        font-weight: 600;
        border-radius: 6px;
        padding: 0.6em 1.2em;
        margin-top: 10px;
        transition: all 0.3s ease-in-out;
    }
    .stButton button:hover {
        background-color: #3A6FA0;
        transform: scale(1.02);
    }
    .stDownloadButton button {
        background-color: #4B8BBE;
        color: white;
        border-radius: 6px;
        padding: 0.6em 1.2em;
        font-weight: 600;
        box-shadow: 0 4px 8px rgba(75, 139, 190, 0.4);
        transition: transform 0.3s ease;
    }
    .stDownloadButton button:hover {
        background-color: #3A6FA0;
        transform: scale(1.03);
    }
    .block-container {
        padding-top: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Page settings
st.set_page_config(
    page_title="AI Task Automator 🎓",
    page_icon="📘",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Header
st.markdown("<h1 style='text-align:center; color:#FFB703;'>🎓 AI Task Automator for Students</h1>", unsafe_allow_html=True)
st.markdown("#### 📚 Enter a topic to get a summarized explanation and download a PowerPoint!")

# Session initialization
if "summary" not in st.session_state:
    st.session_state.summary = None
if "topic" not in st.session_state:
    st.session_state.topic = ""

# Caching
@st.cache_data(show_spinner="🔍 Fetching from web and summarizing...", show_time=True)
def search_and_summarize(topic):
    raw = fetch_google_content(topic)
    if raw.startswith("❌"):
        return raw
    summary = summarize_text_with_gpt(raw, topic)
    return format_notes(topic, summary)

# Input
topic_input = st.text_input("📌 Enter your study topic below:", placeholder="Try 'Quantum Computing' or 'Photosynthesis'")

# Button logic
if st.button("✨ Generate"):
    if not topic_input.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner("🤖 Processing..."):
            result = search_and_summarize(topic_input)
            if result.startswith("❌"):
                st.error(result)
            else:
                st.success("✅ Summary ready!")
                st.session_state.summary = result
                st.session_state.topic = topic_input

# Show summary if available
if st.session_state.summary:
    st.markdown("### 📝 <span style='color:#FFD60A'>AI-Generated Notes</span>", unsafe_allow_html=True)
    st.markdown(f"""
        <div style="background-color: #2B0E3F; padding: 20px; border-radius: 10px;
                    color: #F1F1F1; font-size: 17px; line-height: 1.6; max-height: 450px;
                    overflow-y: auto;">
        <h4>📘 <u>Summarized Notes on <span style="color:#FFB703;">{st.session_state.topic}</span></u></h4>
        <p>{st.session_state.summary.replace("\n", "<br>")}</p>
        </div>
    """, unsafe_allow_html=True)


    ppt_path = generate_ppt(st.session_state.summary, title=st.session_state.topic)

    with open(ppt_path, "rb") as f:
        st.download_button(
            label="📥 Download Presentation",
            data=f,
            file_name=os.path.basename(ppt_path),
            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
        )

# Footer
st.markdown("""
<hr style="border: 1px solid #ccc;">
<p style='text-align:center; color:gray; font-size:14px'>
Made with ❤️ by <b>Saswata</b> · Powered by <b>OpenAI</b> & <b>SerpAPI</b>
</p>
""", unsafe_allow_html=True)
