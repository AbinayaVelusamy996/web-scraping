# web-scraping

📌 Task 1: Scrape Website Content → Convert to PDF

URL: https://realpython.com/
Description:
Use Selenium to open the homepage, select the first tutorial article, extract the article text using BeautifulSoup, and generate a clean PDF containing only the main content.
Expected Output:
A PDF named realpython_article.pdf that includes:
Article title
Tutorial text (cleaned)
No ads, no navigation menus


📌 Task 2: Scrape Paginated Products → Create Consolidated PDF

URL: https://books.toscrape.com/
Description:
Use Selenium to navigate through all pages (50 total). Scrape book title, price, and availability from each page and compile the full dataset. Convert the collected data into a formatted PDF table.
Expected Output:
A PDF named books_catalog_report.pdf containing:
A full table of all 1000 books
Columns: Title, Price, Availability
Clean and readable layout


📌 Task 3 : Download Free PDFs → Extract Text → Create Summary PDF

URL:
https://www.gutenberg.org/ebooks/
Task Description:
Search the Gutenberg site for a keyword (example: “science”).
From the search results, pick the first 5 books that have a working PDF download link.
Download all 5 PDFs to a local folder.
Extract the first page text from each PDF and clean it (remove blank lines or noise).
Generate a single summary PDF that includes for each book:
Title
PDF download link
3–6 clean lines from the first page
Expected Output:
A file named gutenberg_pdf_summary.pdf containing:
Five summary sections
Title, link, and short text preview for each book
Simple and clean layout
