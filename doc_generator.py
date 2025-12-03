from docx import Document
import uuid

def generate_doc(content: str):
    doc = Document()
    doc.add_heading("Legal Document", level=1)

    for line in content.split("\n"):
        doc.add_paragraph(line)

    file_path = f"{uuid.uuid4()}.docx"
    doc.save(file_path)
    return file_path
