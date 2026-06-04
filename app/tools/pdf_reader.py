import fitz
import pytesseract
import os
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


class PDFReader:

    @staticmethod
    def read_file(uploaded_file):

        pdf_bytes = uploaded_file.read()
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")

        full_text = ""

        for page in doc:

            text = page.get_text()

            if text and text.strip():
                full_text += text + "\n"
                continue

            pix = page.get_pixmap()

            img = Image.frombytes(
                "RGB",
                [pix.width, pix.height],
                pix.samples
            )

            ocr_text = pytesseract.image_to_string(img)
            full_text += (ocr_text or "") + "\n"

        return full_text


    @staticmethod
    def read_patient_folder(folder_path):

        full_text = ""

        for file in os.listdir(folder_path):
            if file.endswith(".pdf"):

                file_path = os.path.join(folder_path, file)

                with open(file_path, "rb") as f:
                    fake_uploaded = type("File", (), {"read": f.read})()

                    text = PDFReader.read_file(fake_uploaded) or ""
                    full_text += text + "\n\n"

        return full_text