# SVARA · Voice system experiments

SVARA explores how a microphone, a local language model and speech playback work together. This repository includes experimental integrations, third-party components and older development artifacts.

## Read the pipeline

| Component | Responsibility |
| --- | --- |
| [Main loop](SVARA/main.py) | Coordinate listening, response generation and playback |
| [Speech input](SVARA/STT_Recognition/MainSpeechModule.py) | Detect and transcribe speech |
| [Conversation](SVARA/AI/Text/ChatWithOllama.py) | Send text to a local model |
| [Voice output](SVARA/TTS_Synthesis/CoquiTTS.py) | Convert replies to audio |

For a smaller example of the same approach, see [LocalTalkingAssistance](https://github.com/someshsce/LocalTalkingAssistance). The projects share parts of their voice pipeline.

## Working locally

Create a fresh environment instead of reusing bundled packages. Use your own authorized voice samples and a clean local database. Keep recordings, conversation history and downloaded model files out of commits. Check the original licenses for third-party software and model weights.
