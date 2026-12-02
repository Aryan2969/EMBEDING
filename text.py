from pathlib import Path
from pypdf import PdfReader
from PIL import Image

reader = PdfReader(Path(__file__).resolve().parent / "sample pdf" / "Graphs-Complete-Course (3).pdf")
# ek ek page ko lo directory ke amdar text extract kro text ke ander dal do
print(len(reader.pages))

for page in reader.pages:
    text = page.extract_text()
    print(text)
