from app.tools.pdf_reader import PDFReader

text = PDFReader.read_pdf(
    "sample.pdf"
)

print(text[:500])