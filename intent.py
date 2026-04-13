from langchain_ollama import OllamaLLM
import json


model = OllamaLLM(model="llama3")

def detect_intent(text):

    prompt = f"""
You are an AI assistant that classifies user intent.

Possible intents:
- create_file
- write_code
- summarize
- chat

User message:
{text}

Return ONLY JSON like this:
{{
 "intent": "",
 "filename": ""
}}
"""

    response = model.invoke(prompt)

    try:
        return json.loads(response)
    except:
        return {"intent": "chat"}
