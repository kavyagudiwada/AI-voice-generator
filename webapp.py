import streamlit as st
from elevenlabs.client import ElevenLabs

# Create client with API key
client = ElevenLabs(api_key="7edca2a25f1c0f673fa27d75ed1e857061ea30421db606744387a3697cda7740")

st.title("AI Voice Generator 🎙️")

text = st.text_area("Enter text")

if st.button("Generate Voice"):
    audio = client.text_to_speech.convert(
        text=text,
        voice_id="Xb7hH8MSUJpSbSDYk0k2" #Alice
    )

    # Save audio
    with open("output.mp3", "wb") as f:
        for chunk in audio:
            f.write(chunk)

    st.audio("output.mp3")
    st.download_button("Download Audio", "output.mp3")

# py -m streamlit run webapp.py


    