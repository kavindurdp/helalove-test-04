from pypdf import PdfReader
import sys

try:
    reader = PdfReader("FSI - Sinhala Basic Course - Module 2 - Student Text-1-99_2.pdf")
    # Read first 10 pages to sample content
    text = ""
    for i in range(min(10, len(reader.pages))):
        page = reader.pages[i]
        text += page.extract_text() + "\n"
    
    print(text.encode('utf-8', errors='ignore').decode('utf-8'))
except Exception as e:
    print(f"Error: {e}")
