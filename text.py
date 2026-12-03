"""Extract text from the PDF placed in the same folder as this script."""
from pathlib import Path
from pypdf import PdfReader

base_folder = Path(__file__).resolve().parent
pdf_path = base_folder / "Graphs-Complete-Course (3).pdf"
output_path = base_folder / "extracted_text.txt"

if not pdf_path.exists():
    raise FileNotFoundError(
        f"PDF file not found: {pdf_path}\n"
        "Place 'Graphs-Complete-Course (3).pdf' in the same folder as text.py."
    )

reader = PdfReader(str(pdf_path))
print("Total pages:", len(reader.pages))

all_text = []
for page_number, page in enumerate(reader.pages, start=1):
    page_text = page.extract_text() or ""
    all_text.append(f"\\n--- Page {page_number} ---\\n{page_text}")

output_path.write_text("\\n".join(all_text), encoding="utf-8")
print("Text saved to:", output_path.name)

