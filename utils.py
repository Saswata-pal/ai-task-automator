import os
import requests
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
SERP_API_KEY = os.getenv("SERPAPI_KEY")

def fetch_google_content(topic):
    try:
        params = {
            "engine": "google",
            "q": topic,
            "api_key": SERP_API_KEY,
        }
        res = requests.get("https://serpapi.com/search", params=params)
        data = res.json()

        if "error" in data:
            return f"❌ SerpAPI error: {data['error']}"

        text_content = ""
        for result in data.get("organic_results", []):
            snippet = result.get("snippet")
            if snippet:
                text_content += snippet + "\n"

        return text_content if text_content.strip() else "❌ No content found."
    except Exception as e:
        return f"❌ Error fetching from SerpAPI: {str(e)}"

def summarize_text_with_gpt(text, topic):
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful assistant that prepares concise slide-wise content for students. "
                        "Return only the slide content without any introduction, headings, titles, or explanations before the slides."
                    )
                },
                {
                    "role": "user",
                    "content": f"""Generate presentation content for the topic: **{topic}**

Break the content into 5–7 slides. For each slide, include:

1. A slide title
2. 3–5 bullet points explaining the topic in simple, clear language

Use only the provided content to construct the slides:
{text}

Respond ONLY in the following format:

---
**Slide 1: Title**

- Bullet point 1
- Bullet point 2
- Bullet point 3

---
**Slide 2: Title**

- Bullet point 1
...

⚠️ Do NOT include any heading like "Slide-wise Notes" or any introductory text before the first "---".
"""
                }
            ],
            temperature=0.7,
            max_tokens=800
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ OpenAI summarization failed: {str(e)}"
    
def format_notes(topic, summary_text):
    return summary_text
