
import requests
import time


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


def generate_response(prompt, task_name):
    """
    Send a prompt to Ollama and measure AI generation time.
    """

    data = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_predict": 1500
        }
    }

    try:
        # Record starting time
        start_time = time.time()

        # Send request to Ollama
        response = requests.post(
            OLLAMA_URL,
            json=data,
            timeout=(10, 600)
        )

        response.raise_for_status()

        # Record ending time
        end_time = time.time()

        # Calculate total generation time
        total_time = round(end_time - start_time, 2)

        print(f"\n{task_name} Generation Time: {total_time} seconds")

        return response.json()["response"]

    except requests.exceptions.ConnectionError:
        return "Error: Ollama is not running."

    except requests.exceptions.RequestException as error:
        print(f"\n{task_name} Error: {error}")
        return f"Error: {error}"


def generate_summary(notes):
    """
    Generate a short summary of lecture notes.
    """

    prompt = f"""
    You are an expert teacher.

    Read the following lecture notes and create:
    1. A short and easy summary.
    2. Important headings.
    3. Key points for exam preparation.

    Use simple English.

    Lecture Notes:
    {notes}
    """

    return generate_response(prompt, "Summary")


def generate_mcqs(notes):
    """
    Generate exactly 10 MCQs from lecture notes.
    """

    prompt = f"""
    You are an expert teacher.

    Create exactly 10 multiple-choice questions
    from the following lecture notes.

    Requirements:
    1. Each question must have 4 options: A, B, C, and D.
    2. Give the correct answer.
    3. Give a short explanation (one sentence).
    4. Use simple English.
    5. Do not repeat questions.
    6. Keep the output concise.

    Lecture Notes:
    {notes}
    """

    return generate_response(prompt, "MCQs")
