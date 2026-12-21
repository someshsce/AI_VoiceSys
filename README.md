# SVARA
**Voice assistant integration experiments**

SVARA is an earlier exploration of how to coordinate microphone input, a local conversation model and speech playback. Start with the [main loop](SVARA/main.py) to see how a turn moves between those components.

## Code map

| Component | Responsibility |
| --- | --- |
| [Recognition](SVARA/STT_Recognition/MainSpeechModule.py) | Capture audio, detect an activation signal and transcribe the next utterance. |
| [Conversation](SVARA/AI/Text/ChatWithOllama.py) | Pass text to Ollama using `gemma:2b` and maintain conversation context. |
| [Synthesis](SVARA/TTS_Synthesis/CoquiTTS.py) | Load XTTS-v2, render audio to a WAV file and play the result. |
| [Tool experiments](SVARA/AI/tools) | Separate integrations for tasks such as reminders, weather and search. Their presence does not imply the main loop calls each one. |

## Comparing the implementations

[Local Talking Assistant](https://github.com/someshsce/LocalTalkingAssistance) shares the main loop and speech recognizer. Compare its `gemma3:1b` chat configuration and playback handler with this version. Use the same synthetic prompt and measure transcription, reply generation and playback separately.

## Working locally

This is a development snapshot with native dependencies and third-party components. Use a fresh environment and review the imports before running it. Relative audio paths assume the `SVARA` directory as the working directory.

- Start Ollama and provision the configured model with `ollama pull gemma:2b`.
- Check microphone access, recognition assets, XTTS configuration and platform compatibility.
- Use an empty local history store and an authorised voice sample. Keep personal data and model weights out of commits.
- Inspect the local speech path before enabling any external tool. Review third-party licences separately.

For a more focused setup guide, start with the companion project linked above.
