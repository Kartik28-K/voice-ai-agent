
import streamlit as st
from speech_to_text import transcribe_audio
from intent import detect_intent
from intent import detect_intent
from agent import execute_tool


st.title('Voice_Control_Agent')

# case 1
upload_file = st.file_uploader('Upload an audio file', type=['wav', 'mp3'])

# case 2
audio_value = st.audio_input("Record your query", sample_rate=48000)

audio_path = None
if(upload_file is not None):

    audio_path = 'input_audio.wav'
    with open(audio_path, 'wb') as f:
        f.write(upload_file.read())

    st.success('file taken successfully 👍')
    st.audio(audio_path)
elif(audio_value is not None):

    audio_path = 'input_audio.wav'
    with open(audio_path, 'wb') as f:
        f.write(audio_value.read())

    st.success('recorded successfully 👍')
    st.audio(audio_path)

if audio_path:

    text = transcribe_audio(audio_path)

    st.subheader("Transcription")

    st.write(text)

    intent_data = detect_intent(text)

    st.subheader("Detected Intent")
    st.write(intent_data["intent"])

    result = execute_tool(intent_data, text)

    st.subheader("Action Result")
    st.write(result)
