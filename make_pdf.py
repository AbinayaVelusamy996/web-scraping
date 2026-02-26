# import json
# from fpdf import FPDF
#
# # Load scraped data (JSON file)
# with open("books_data.json", "r", encoding="utf-8") as f:
#     books = json.load(f)
#
# # PDF setup
# pdf = FPDF()
# pdf.add_page()
#
# # Add Unicode font
# pdf.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)
# pdf.set_font("DejaVu", size=16)
#
# # Title
# pdf.cell(0, 10, "Books Catalog Report", ln=True)
#
# # Table header
# pdf.set_font("DejaVu", size=11)
# pdf.set_fill_color(200, 220, 255)
# pdf.cell(110, 8, "Title", border=1, fill=True)
# pdf.cell(30, 8, "Price", border=1, fill=True)
# pdf.cell(30, 8, "Availability", border=1, fill=True, ln=True)
#
# # Table rows
# pdf.set_font("DejaVu", size=9)
#
# for b in books:
#     title = b["title"]
#     price = b["price"]
#     avail = b["availability"]
#
#     # Limit long title but avoid encoding issues
#     safe_title = title[:60]
#
#     pdf.cell(110, 8, safe_title, border=1)
#     pdf.cell(30, 8, price, border=1)
#     pdf.cell(30, 8, avail, border=1, ln=True)
#
# # Export PDF
# pdf.output("books_catalog_report.pdf")
#
# print("PDF CREATED SUCCESSFULLY!")


import json
from fpdf import FPDF

# Load scraped data
with open("books_data.json", "r", encoding="utf-8") as f:
    books = json.load(f)

pdf = FPDF()
pdf.add_page()

# ✅ Unicode font
pdf.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)
pdf.set_font("DejaVu", size=16)

# Title
pdf.cell(0, 10, "Books Catalog Report", ln=True, align="C")
pdf.ln(4)

# Table header
pdf.set_font("DejaVu", size=11)
pdf.set_fill_color(200, 220, 255)

pdf.cell(110, 8, "Title", border=1, fill=True)
pdf.cell(30, 8, "Price", border=1, fill=True)
pdf.cell(40, 8, "Availability", border=1, fill=True, ln=True)

# Table rows
pdf.set_font("DejaVu", size=9)

for b in books:
    title = b["title"][:60]    # prevent overflow
    price = b["price"]         # ✅ £ symbol preserved
    availability = b["availability"]

    pdf.cell(110, 8, title, border=1)
    pdf.cell(30, 8, price, border=1)
    pdf.cell(40, 8, availability, border=1, ln=True)

# Save PDF
pdf.output("books_catalog_report.pdf")

print("PDF CREATED SUCCESSFULLY!")
