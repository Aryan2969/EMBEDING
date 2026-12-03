
from pypdf import PDFreader

file_path = "data/company_rules.pdf"
loader = PDFLoader(file_path)
documents = loader.load()
for doc in documents:
    print(doc.page_content)
