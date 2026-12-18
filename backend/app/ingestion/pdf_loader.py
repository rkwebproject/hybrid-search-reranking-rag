from pypdf import PdfReader

def extract_text(file_path):
    reader = PdfReader(file_path)
    pages = []

    for page_number, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        pages.append({
            "page": page_number + 1,
            "content": text
        })

    return pages


