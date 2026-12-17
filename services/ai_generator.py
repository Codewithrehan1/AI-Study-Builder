
# import requests


# OLLAMA_URL = "http://localhost:11434/api/generate"
# MODEL_NAME = "qwen2.5:3b"


# def generate_response(prompt):
#     """
#     Send a prompt to Ollama and get an AI response.
#     """

#     data = {
#         "model": MODEL_NAME,
#         "prompt": prompt,
#         "stream": False
#     }

#     try:
#         response = requests.post(
#             OLLAMA_URL,
#             json=data,
#             timeout=300
#         )

#         response.raise_for_status()

#         return response.json()["response"]

#     except requests.exceptions.ConnectionError:
#         return "Error: Ollama is not running."

#     except requests.exceptions.RequestException as error:
#         return f"Error: {error}"


# def generate_summary(notes):
#     """
#     Generate a short summary of lecture notes.
#     """

#     prompt = f"""
#     You are an expert teacher.

#     Read the following lecture notes and create:
#     1. A short and easy summary.
#     2. Important headings.
#     3. Key points for exam preparation.

#     Use simple English.

#     Lecture Notes:
#     {notes}
#     """

#     return generate_response(prompt)


# def generate_mcqs(notes):
#     """
#     Generate exactly 10 MCQs from lecture notes.
#     """

#     prompt = f"""
#     You are an expert teacher.

#     Create exactly 10 multiple-choice questions
#     from the following lecture notes.

#     Requirements:
#     1. Each question must have 4 options.
#     2. Options must be A, B, C, and D.
#     3. Give the correct answer.
#     4. Give a short explanation.
#     5. Use simple English.
#     6. Do not repeat questions.

#     Lecture Notes:
#     {notes}
#     """

#     return generate_response(prompt)
