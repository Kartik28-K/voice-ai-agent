import os
from langchain_ollama import OllamaLLM


OUTPUT_DIR = "output"

def create_file(filename):

    path = os.path.join(OUTPUT_DIR, filename)

    with open(path, "w") as f:
        f.write("")

    return f"File {filename} created in output folder"


def write_code(filename, code):

    path = os.path.join(OUTPUT_DIR, filename)

    with open(path, "w") as f:
        f.write(code)

    return f"Code written to {filename}"




llm = OllamaLLM(model="llama3")

def summarize_text(text):

    prompt = f"Summarize the following text:\n{text}"

    summary = llm.invoke(prompt)

    return summary


def chat(text):

    response = llm.invoke(text)

    return response