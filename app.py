from elevenlabs import generate, play, set_api_key

# Paste your API key here
set_api_key("7edca2a25f1c0f673fa27d75ed1e857061ea30421db606744387a3697cda7740")

text = input("Enter text to convert to speech: ")

audio = generate(
    text=text,
    voice="Alice" #Alice
)

play(audio)

