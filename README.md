# Voice-Controlled Local AI Agent

## Overview

This project implements a **voice-controlled AI agent** that can accept audio input, understand the user’s intent, and execute actions on the local machine.
The system converts speech into text, classifies the user's request, and performs operations such as creating files, writing code, summarizing text, or engaging in general chat.

The application also provides a **web-based user interface** where users can upload audio or record speech and see the entire processing pipeline in real time.

---

# Features

* Audio input via **microphone recording**
* Audio input via **file upload (.wav or .mp3)**
* **Speech-to-Text transcription** using Whisper
* **Intent detection using a Large Language Model**
* Local **tool execution**
* Interactive **Streamlit UI**
* Secure file operations limited to the `output/` folder

Supported intents:

* Create a file
* Write code into a file
* Summarize text
* General chat

---

# System Architecture

The system follows a modular pipeline architecture.

```
User Audio
     │
     ▼
Streamlit UI
     │
     ▼
Speech-to-Text (Whisper)
     │
     ▼
Transcribed Text
     │
     ▼
Intent Detection (LLM via Ollama)
     │
     ▼
Tool Router
     │
     ▼
Local Tool Execution
     │
     ▼
Result Displayed in UI
```

---

# Project Structure

```
voice-ai-agent
│
├── app.py              # Streamlit UI
├── stt.py              # Speech-to-Text module
├── intent.py           # Intent detection
├── tools.py            # Tool implementations
├── agent.py            # Tool routing logic
│
├── output/             # Generated files are saved here
│
├── requirements.txt
└── README.md
```

---

# How It Works

### 1. Audio Input

Users can either:

* Record audio directly using the microphone.
* Upload an existing `.wav` or `.mp3` file.

### 2. Speech-to-Text

The audio is converted into text using **Whisper**.

Example:

```
Audio:
"Create a python file with retry logic"

Transcription:
Create a python file with retry logic
```

### 3. Intent Detection

A Large Language Model running locally via **Ollama** analyzes the transcribed text and classifies the intent.

Example output:

```json
{
 "intent": "create_file",
 "filename": "retry.py"
}
```

### 4. Tool Execution

Based on the detected intent, the agent executes the appropriate tool.

Examples:

 Intent       Action                   
 create_file  creates a file           
 write_code   generates and saves code 
 summarize    summarizes text          
 chat         general LLM response     

All file operations are restricted to the **output/** directory to prevent accidental system modifications.

### 5. UI Output

The interface displays:

* Transcribed text
* Detected intent
* Executed action
* Final result

---

# Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/voice-ai-agent.git
cd voice-ai-agent
```

---

# Install Required System Dependencies

## Install Ollama

Ollama is used to run a **local Large Language Model**.

Download from:

https://ollama.com

After installing, run:

```bash
ollama pull llama3
```

This downloads the Llama3 model used for intent detection and chat.

---

## Install FFmpeg

FFmpeg is required for audio processing.

### Mac (Homebrew)

```bash
brew install ffmpeg
```

### Ubuntu

```bash
sudo apt install ffmpeg
```

### Windows

Download from:

https://ffmpeg.org/download.html

Add FFmpeg to your system PATH.

---

# Install Python Dependencies

Create a virtual environment :

```bash
python -m venv venv
source venv/bin/activate
```

Install required packages:

```bash
pip install -r requirements.txt
```

Typical dependencies include:

```
streamlit
openai-whisper
torch
langchain
langchain-community
```

---

# Running the Application

Start the Streamlit interface:

```bash
streamlit run app.py
```

Then open the browser at:

```
http://localhost:8501
```

---

# Example Usage

### Example 1 — Create File

User audio:

```
Create a python file called hello.py
```

System result:

```
Intent: create_file
Action: hello.py created
Location: output/hello.py
```

---

### Example 2 — Write Code

User audio:

```
Write python code for retry logic
```

Result:

```
Intent: write_code
Action: code generated
File: output/retry.py
```

---

### Example 3 — Summarize Text

User audio:

```
Summarize the following text: Artificial intelligence is transforming industries...
```

Result:

```
Intent: summarize
Output: short summary generated
```

---


# Security Considerations

To prevent unintended system changes:

* All generated files are stored only inside the **output/** directory.
* No external file paths are allowed.

---

# Future Improvements

Possible enhancements:

* Compound command support
* Conversation memory
* Human confirmation before file creation
* Model benchmarking
* Multiple tool chaining

---

# Demo Video

A short demo video showcasing the system functionality can be found here:

```
https://www.youtube.com/watch?v=eJ9lcSyK22w
```

---

# Technical Article

A detailed explanation of the system architecture and development process is available here:

```
https://medium.com/@kartikkumar2852003/building-a-voice-controlled-local-ai-agent-with-whisper-ollama-and-streamlit-50dd8f669233
```

---

# License

This project is for educational and internship evaluation purposes.
