# test/test_ocr.py

from app.tools.pdf_reader import PDFReader

with open(
    "patient 2 (1).pdf",
    "rb"
) as f:

    text = PDFReader.read_file(f)

print(text[:5000])