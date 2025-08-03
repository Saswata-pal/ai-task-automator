# 🎓 AI Task Automator for Students

This Streamlit web app helps students quickly generate summarized educational notes and professional PowerPoint slides based on any topic. It uses **OpenAI GPT**, **SerpAPI**, and **Unsplash API** to fetch content, summarize it, and attach relevant images automatically to slides.

---

## 🚀 Features

- 📌 Enter any educational topic (e.g., "Photosynthesis", "Quantum Computing")
- 🤖 Auto-fetches content using Google Search (via SerpAPI)
- ✨ Summarizes the topic into slide-wise format using GPT
- 🖼️ Adds relevant image from Unsplash for each slide
- 📥 Download as a PowerPoint (.pptx) file
- 🎨 Light and Dark theme support (configurable in `slides_generator.py`)
- 🧠 Built using Streamlit, OpenAI, SerpAPI, python-pptx

---

## 🔧 Setup Instructions

1. **Clone the repository**  
```bash
git clone https://github.com/Saswata-pal/ai-task-automator.git
cd ai-task-automator
```
2. **Optional Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate       # Linux/macOS
venv\Scripts\activate          # Windows
```
3. **Install dependencies**
```bash
pip install -r requirements.txt
```
4. **Add your API keys to a .env file**
```bash
OPENAI_API_KEY=your_openai_api_key
SERPAPI_KEY=your_serpapi_key
```
5. **Run locally**
```bash
streamlit run ui.py
```

**Demo**
