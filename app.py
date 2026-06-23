import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

question = input("Ask me anything: ")

data = {
    "model": MODEL,
    "prompt": question,
    "stream": False
}

response = requests.post(OLLAMA_URL, json=data)

if response.status_code == 200:
    answer = response.json()["response"]
    print("\nAI:", answer)
else:
    print("Error:", response.text)
