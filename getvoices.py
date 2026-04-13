from elevenlabs import ElevenLabs

client = ElevenLabs(api_key="7edca2a25f1c0f673fa27d75ed1e857061ea30421db606744387a3697cda7740")


voices = client.voices.get_all()

for v in voices.voices:
    print(v.name, "->", v.voice_id)


