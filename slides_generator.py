from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import re, os, requests, openai

openai.api_key = os.getenv("OPENAI_API_KEY")
UNSPLASH_KEY = os.getenv("UNSPLASH_ACCESS_KEY")

def extract_slide_keyword(text):
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Extract one meaningful keyword from this educational content for finding an image. Just reply with the keyword."},
                {"role": "user", "content": text}
            ],
            max_tokens=10,
            temperature=0.3
        )
        return response.choices[0].message.content.strip().split()[0]
    except Exception:
        return "education"

def fetch_image(keyword, filename):
    try:
        url = f"https://api.unsplash.com/photos/random?query={keyword}&client_id={UNSPLASH_KEY}"
        res = requests.get(url).json()
        img_url = res["urls"]["regular"]
        img_data = requests.get(img_url).content
        with open(filename, "wb") as f:
            f.write(img_data)
        return filename
    except Exception:
        return "placeholder.jpg"

def generate_ppt(text, title="AI Summary", theme="Light"):
    prs = Presentation()

    def set_background(slide, theme="Light"):
        color = (245, 245, 245) if theme == "Light" else (30, 30, 30)
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(*color)

    def font_color(theme):
        return RGBColor(30, 30, 30) if theme == "Light" else RGBColor(230, 230, 230)

    # --- Title Slide ---
    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.shapes.title.text = title
    subtitle = title_slide.placeholders[1]
    subtitle.text = "Generated with AI ✨"
    subtitle.text_frame.paragraphs[0].font.color.rgb = font_color(theme)

    # --- Parse Slides from Text ---
    slides = text.split('---')
    for idx, slide_text in enumerate(slides):
        if not slide_text.strip():
            continue

        lines = slide_text.strip().splitlines()
        slide_title = "Untitled Slide"
        bullets = []

        for line in lines:
            if line.startswith("**") and line.endswith("**"):
                slide_title = re.sub(r'\*\*(.*?)\*\*', r'\1', line)
            elif line.startswith("-") or line.startswith("•") or line.startswith("*"):
                bullets.append(line.strip("-•* ").strip())

        # Create slide
        slide = prs.slides.add_slide(prs.slide_layouts[5])
        set_background(slide, theme)

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
        title_tf = title_box.text_frame
        title_tf.text = slide_title
        title_tf.paragraphs[0].font.size = Pt(28)
        title_tf.paragraphs[0].font.bold = True
        title_tf.paragraphs[0].font.color.rgb = font_color(theme)

        # Bullets
        content_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.3), Inches(6.5), Inches(5))
        tf = content_box.text_frame
        tf.word_wrap = True

        for bullet in bullets:
            p = tf.add_paragraph()
            p.text = bullet
            p.font.size = Pt(20)
            p.font.name = "Calibri"
            p.font.color.rgb = font_color(theme)
            p.level = 1

        # Auto Image
        keyword = extract_slide_keyword(" ".join(bullets))
        image_path = fetch_image(keyword, f"slide_img_{idx}.jpg")
        try:
            slide.shapes.add_picture(image_path, Inches(7), Inches(0.5), width=Inches(2.3), height=Inches(1.5))
        except:
            pass

    # Save
    file_path = f"{title.replace(' ', '_')}.pptx"
    prs.save(file_path)
    return file_path
