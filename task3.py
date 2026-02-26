# import os
# import requests
# from bs4 import BeautifulSoup
# from fpdf import FPDF
# from ebooklib import epub
#
#
# keyword = "adventure"
#
# search_url = f"https://www.gutenberg.org/ebooks/search/?query={keyword}"
# response = requests.get(search_url)
# soup = BeautifulSoup(response.text, "html.parser")
#
#
# books = []
#
# for book_item in soup.select(".booklink")[:50]:  # check first 50 results
#     title = book_item.select_one(".title").text.strip()
#     link = "https://www.gutenberg.org" + book_item.a['href']
#
#     book_page = requests.get(link)
#     book_soup = BeautifulSoup(book_page.text, "html.parser")
#
#     epub_tag = book_soup.find("a", href=lambda x: x and x.endswith(".epub.noimages"))
#     if epub_tag:
#         epub_link = epub_tag['href']
#         if epub_link.startswith("/"):
#             epub_link = "https://www.gutenberg.org" + epub_link
#         books.append({"title": title, "epub_link": epub_link})
#
#     if len(books) == 5:
#         break
#
# if not books:
#     print("No EPUBs found! Try a different keyword.")
#     exit()
#
# # ---------------- Step 3: Download EPUBs ----------------
# os.makedirs("epubs", exist_ok=True)
# for i, book in enumerate(books):
#     epub_path = f"epubs/book_{i + 1}.epub"
#     print(f"Downloading: {book['title']}")
#     r = requests.get(book['epub_link'])
#     with open(epub_path, "wb") as f:
#         f.write(r.content)
#     book['epub_path'] = epub_path
# print("All EPUBs downloaded.\n")
#
# # ---------------- Step 4: Extract first 3-6 lines ----------------
# for book in books:
#     try:
#         book_obj = epub.read_epub(book['epub_path'])
#         text = ""
#         for item in book_obj.get_items():
#             if isinstance(item, epub.EpubHtml):
#                 content = BeautifulSoup(item.get_content(), "html.parser").get_text()
#                 text += content + "\n"
#         lines = [line.strip() for line in text.split("\n") if line.strip()]
#         book['summary'] = "\n".join(lines[:6])
#         print(f"Text extracted for: {book['title']}")
#     except Exception as e:
#         print(f"Failed to extract text for {book['title']}: {e}")
#         book['summary'] = "Text extraction failed."
#
# # ---------------- Step 5: Create summary PDF ----------------
# pdf = FPDF()
# pdf.add_page()
#
# # ---------------- Register DejaVuSans font for Unicode ----------------
# # Make sure DejaVuSans.ttf is in the same folder as this script
# pdf.add_font('DejaVu', '', 'DejaVuSans.ttf', uni=True)
# pdf.add_font('DejaVu', 'B', 'DejaVuSans.ttf', uni=True)
# pdf.add_font('DejaVu', 'I', 'DejaVuSans.ttf', uni=True)
# pdf.add_font('DejaVu', 'BI', 'DejaVuSans.ttf', uni=True)
#
# pdf.set_font('DejaVu', 'B', 16)
# pdf.cell(0, 10, "Gutenberg Summary PDF", ln=True, align="C")
# pdf.ln(10)
#
# for book in books:
#     pdf.set_font('DejaVu', 'B', 14)
#     pdf.multi_cell(0, 8, f"Title: {book['title']}")
#
#     pdf.set_font('DejaVu', 'U', 12)
#     pdf.set_text_color(0, 0, 255)
#     pdf.multi_cell(0, 8, f"EPUB Link: {book['epub_link']}")
#
#     pdf.set_text_color(0, 0, 0)
#     pdf.set_font('DejaVu', '', 12)
#     pdf.multi_cell(0, 8, f"Summary:\n{book['summary']}")
#     pdf.ln(10)
#
# pdf.output("gutenberg_summary.pdf")
# print("\nSummary PDF created: gutenberg_summary.pdf")


#
# import requests
# from bs4 import BeautifulSoup
# from fpdf import FPDF
# from ebooklib import epub
# from io import BytesIO
#
# # ---------------- CONFIG ----------------
# KEYWORD = "adventure"
# BASE_URL = "https://www.gutenberg.org"
# OUT_PDF = "gutenberg_pdf_summary.pdf"
# # ----------------------------------------
#
# # ---------------- Step 1: Search Gutenberg ----------------
# search_url = f"{BASE_URL}/ebooks/search/?query={KEYWORD}"
# response = requests.get(search_url)
# response.encoding = "utf-8"
# soup = BeautifulSoup(response.text, "html.parser")
#
# books = []
#
# # Find first 5 books
# for book_item in soup.select(".booklink")[:50]:
#     title = book_item.select_one(".title").text.strip()
#     book_page_url = BASE_URL + book_item.a['href']
#
#     book_page = requests.get(book_page_url)
#     book_page.encoding = "utf-8"
#     book_soup = BeautifulSoup(book_page.text, "html.parser")
#
#     # Check if EPUB exists (for text extraction)
#     epub_tag = book_soup.find(
#         "a",
#         href=lambda x: x and x.endswith(".epub.noimages")
#     )
#
#     if epub_tag:
#         books.append({
#             "title": title,
#             "book_page_link": book_page_url,  # link to Gutenberg page
#             "epub_link": BASE_URL + epub_tag["href"] if epub_tag["href"].startswith("/") else epub_tag["href"]
#         })
#
#     if len(books) == 5:
#         break
#
# if not books:
#     print("No EPUBs found for this keyword.")
#     exit()
#
# print("Found 5 books.\n")
#
# # ---------------- Step 2: Extract text from EPUB in memory ----------------
# for book in books:
#     try:
#         print(f"Extracting text: {book['title']}")
#         r = requests.get(book["epub_link"])
#         epub_bytes = BytesIO(r.content)
#         book_obj = epub.read_epub(epub_bytes)
#
#         text = ""
#         for item in book_obj.get_items():
#             if isinstance(item, epub.EpubHtml):
#                 content = BeautifulSoup(item.get_content(), "html.parser").get_text()
#                 text += content + "\n"
#
#         # Clean 3–6 lines
#         lines = [line.strip() for line in text.split("\n") if line.strip()]
#         book["summary"] = "\n".join(lines[:6])
#
#     except Exception as e:
#         book["summary"] = "Text extraction failed."
#
# # ---------------- Step 3: Create Summary PDF ----------------
# pdf = FPDF()
# pdf.set_auto_page_break(auto=True, margin=15)
# pdf.add_page()
#
# # Unicode font
# pdf.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)
#
# pdf.set_font("DejaVu", "", 16)
# pdf.cell(0, 10, "Gutenberg EPUB Summary", ln=True, align="C")
# pdf.ln(10)
#
# for book in books:
#     # Title
#     pdf.set_font("DejaVu", "", 14)
#     pdf.multi_cell(0, 8, f"Title: {book['title']}")
#
#     # Clickable Gutenberg book page link ✅
#     pdf.set_font("DejaVu", "", 12)
#     pdf.set_text_color(0, 0, 255)
#     pdf.write(8, "Book Page: ")
#     pdf.write(8, book["book_page_link"], link=book["book_page_link"])
#     pdf.ln(10)
#
#     # Summary
#     pdf.set_text_color(0, 0, 0)
#     pdf.set_font("DejaVu", "", 12)
#     pdf.multi_cell(0, 8, f"Summary:\n{book['summary']}")
#     pdf.ln(10)
#
# pdf.output(OUT_PDF)
# print(f"\n✅ Summary PDF created: {OUT_PDF}")


import requests
from bs4 import BeautifulSoup
from fpdf import FPDF
from ebooklib import epub
from io import BytesIO

# ---------------- CONFIG ----------------
KEYWORD = "adventure"
BASE_URL = "https://www.gutenberg.org"
OUT_PDF = "gutenberg_pdf_summary.pdf"
# ----------------------------------------

# ---------------- Step 1: Search Gutenberg ----------------
search_url = f"{BASE_URL}/ebooks/search/?query={KEYWORD}"
response = requests.get(search_url)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

books = []

# Find first 5 books with EPUB
for book_item in soup.select(".booklink")[:50]:
    title = book_item.select_one(".title").text.strip()
    book_page_url = BASE_URL + book_item.a['href']  # Gutenberg book page

    book_page = requests.get(book_page_url)
    book_page.encoding = "utf-8"
    book_soup = BeautifulSoup(book_page.text, "html.parser")

    # EPUB exists? (for text extraction)
    epub_tag = book_soup.find(
        "a",
        href=lambda x: x and x.endswith(".epub.noimages")
    )

    if epub_tag:
        books.append({
            "title": title,
            "book_page_link": book_page_url,  # link to Gutenberg page (clickable)
            "epub_link": BASE_URL + epub_tag["href"] if epub_tag["href"].startswith("/") else epub_tag["href"]
        })

    if len(books) == 5:
        break

if not books:
    print("No EPUBs found for this keyword.")
    exit()

print("Found 5 books.\n")

# ---------------- Step 2: Extract text from EPUB in memory ----------------
for book in books:
    try:
        print(f"Extracting text: {book['title']}")
        r = requests.get(book["epub_link"])
        epub_bytes = BytesIO(r.content)
        book_obj = epub.read_epub(epub_bytes)

        text = ""
        for item in book_obj.get_items():
            if isinstance(item, epub.EpubHtml):
                content = BeautifulSoup(item.get_content(), "html.parser").get_text()
                text += content + "\n"

        # Clean first 3–6 lines
        lines = [line.strip() for line in text.split("\n") if line.strip()]
        book["summary"] = "\n".join(lines[:6])

    except Exception as e:
        book["summary"] = "Text extraction failed."

# ---------------- Step 3: Create Summary PDF ----------------
pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# Unicode-safe font
pdf.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)

pdf.set_font("DejaVu", "", 16)
pdf.cell(0, 10, "Gutenberg EPUB Summary", ln=True, align="C")
pdf.ln(10)

for book in books:
    # Title
    pdf.set_font("DejaVu", "", 14)
    pdf.multi_cell(0, 8, f"Title: {book['title']}")

    # Clickable Gutenberg book page link ✅ opens browser
    pdf.set_font("DejaVu", "", 12)
    pdf.set_text_color(0, 0, 255)
    pdf.cell(0, 8, "Click here to open book page", ln=True, link=book["book_page_link"])
    pdf.ln(5)

    # Summary
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("DejaVu", "", 12)
    pdf.multi_cell(0, 8, f"Summary:\n{book['summary']}")
    pdf.ln(10)

pdf.output(OUT_PDF)
print(f"\n✅ Summary PDF created: {OUT_PDF}")

