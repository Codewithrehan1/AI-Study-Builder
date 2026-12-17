
from pathlib import Path

from services.pdf_reader import read_file
from services.ai_generator import generate_summary, generate_mcqs


def main():

    print("\n===== AI STUDY BUILDER =====\n")

    file_name = input("Enter your PDF or TXT file name: ").strip()

    file_path = Path("input") / file_name

    try:
        print("\nReading lecture notes...")

        notes = read_file(file_path)

        if not notes:
            print("Error: No text found in the file.")
            return

        print("Lecture notes loaded successfully!")

        print("\nGenerating summary...")

        summary = generate_summary(notes)

        print("\nGenerating 10 MCQs...")

        mcqs = generate_mcqs(notes)

        output_folder = Path("output")
        output_folder.mkdir(exist_ok=True)

        (output_folder / "summary.txt").write_text(
            summary, encoding="utf-8"
        )

        (output_folder / "mcqs.txt").write_text(
            mcqs, encoding="utf-8"
        )

        print("\n===== COMPLETED =====")
        print("Summary saved in output/summary.txt")
        print("MCQs saved in output/mcqs.txt")

    except FileNotFoundError as error:
        print(f"Error: {error}")

    except Exception as error:
        print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()

