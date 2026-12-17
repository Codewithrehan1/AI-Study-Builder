
import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "qwen2.5:3b",
    "prompt": "Explain Python in simple English with 3 examples.",
    "stream": False
}

try:
    response = requests.post(
        url,
        json=data,
        timeout=300
    )

    response.raise_for_status()

    result = response.json()

    print("\n===== QWEN RESPONSE =====\n")
    print(result["response"])

except requests.exceptions.RequestException as error:
    print("Connection error:", error)
