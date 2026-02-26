

import time
import html
from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle


# ===================== SELENIUM =====================
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

print("Opening RealPython tutorial page...")
driver.get("https://realpython.com/python-lists-tuples/")
time.sleep(4)

page_html = driver.page_source
driver.quit()


# ===================== BEAUTIFULSOUP =====================
soup = BeautifulSoup(page_html, "html.parser")

title = soup.find("h1").get_text(strip=True)

content = soup.find("div", class_="article-body")
if not content:
    content = soup.find("article")

if not content:
    print(" Article content not found")
    exit()


# ===================== PDF =====================
doc = SimpleDocTemplate("realpython_article.pdf")
styles = getSampleStyleSheet()

# Custom styles
title_style = styles["Title"]

h2_style = ParagraphStyle(
    "H2Style",
    parent=styles["Heading2"],
    fontSize=14,
    spaceBefore=16,
    spaceAfter=8
)

h3_style = ParagraphStyle(
    "H3Style",
    parent=styles["Heading3"],
    fontSize=12,
    spaceBefore=14,
    spaceAfter=6
)

body_style = ParagraphStyle(
    "BodyStyle",
    parent=styles["BodyText"],
    fontSize=11,
    spaceAfter=6
)

story = []

# Title
story.append(Paragraph(html.escape(title), title_style))
story.append(Spacer(1, 20))


# ===================== CONTENT LOOP =====================
for tag in content.find_all(["h2", "h3", "p", "ul"], recursive=True):

    if tag.name == "h2":
        story.append(
            Paragraph(f"<b>{html.escape(tag.get_text(strip=True))}</b>", h2_style)
        )

    elif tag.name == "h3":
        story.append(
            Paragraph(f"<b>{html.escape(tag.get_text(strip=True))}</b>", h3_style)
        )

    elif tag.name == "p":
        text = tag.get_text(strip=True)
        if text:
            story.append(
                Paragraph(html.escape(text), body_style)
            )

    elif tag.name == "ul":
        for li in tag.find_all("li"):
            story.append(
                Paragraph("• " + html.escape(li.get_text(strip=True)), body_style)
            )
        story.append(Spacer(1, 6))


doc.build(story)

print("\n✅ TASK COMPLETED SUCCESSFULLY")
print("📄 PDF generated: realpython_article.pdf")

