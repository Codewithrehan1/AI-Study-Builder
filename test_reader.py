
from services.pdf_reader import read_file

text = read_file("input/FM 1.pdf")

print("\n===== PDF CONTENT =====\n")
print(text[:4000])
