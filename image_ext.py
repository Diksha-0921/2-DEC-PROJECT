from pypdf import PdfReader
from PIL import Image
from pytesseract import pytesseract
from pathlib import Path

path = Path("/Users/diksha/Desktop/PYTHON/sample pdf/07-Diameter.pdf")
output_folder = Path("output/images")
output_folder.mkdir(parents=True,exist_ok=True)

reader =PdfReader(path)
print(f"Number of pages in the pdf:{len(reader.pages)}")
print(f"extracting images from {path} and saving to {output_folder}")

with open(path,"w", encoding="utf=8") as file:
    