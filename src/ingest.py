from pypdf import PdfReader

reader = PdfReader("data/sample.pdf")

def extract_from_pdf():
    reader = PdfReader("data/sample.pdf")
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text