from docx import Document

def read_docx(file_path):
    doc = Document(file_path)
    for para in doc.paragraphs:
        print(para.text)

if __name__ == "__main__":
    read_docx("写作纲要及自查细则.docx")
