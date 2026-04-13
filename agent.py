from tools import create_file, write_code, summarize_text, chat

def execute_tool(intent_data, user_text):

    intent = intent_data.get("intent")
    filename = intent_data.get("filename", "file.txt")

    if intent == "create_file":
        return create_file(filename)

    elif intent == "write_code":

        code = f"# Code generated for request\n# {user_text}"

        return write_code(filename, code)

    elif intent == "summarize":
        return summarize_text(user_text)

    else:
        return chat(user_text)