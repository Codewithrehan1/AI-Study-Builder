from pypdf import PdfReader
from pathlib import Path


def read_file(file_path):
    """
    Read PDF or TXT lecture notes and return text.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        reader = PdfReader(str(file_path))

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text.strip()

    elif extension == ".txt":
        return file_path.read_text(encoding="utf-8").strip()

    else:
        raise ValueError("Only PDF and TXT files are supported.")
