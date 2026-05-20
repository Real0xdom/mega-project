# Mega Project

This project is a voice-assistant experiment that combines speech recognition, LLM responses, text-to-speech output, and optional web-style search summarization. It is built as a desktop Python prototype for hands-free interaction.

## Features

- Voice-driven chat mode
- Voice-driven action mode
- Groq-powered responses through the OpenAI-compatible client
- ElevenLabs text-to-speech playback
- Optional Exa-powered search summaries

## Files

- `main.py` contains the interactive voice assistant flow
- `test.py` is a small ElevenLabs speech test
- `requirements.txt` lists the Python dependencies
- `.env.example` documents the required API keys

## Required environment variables

```env
GROQ_API_KEY=your_groq_api_key_here
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
EXA_API_KEY=your_exa_api_key_here
```

`EXA_API_KEY` is optional if you only want the voice/chat flow.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

## Run

```bash
python main.py
```

## Notes

- The script currently uses a fixed microphone device index. If your microphone is different, update `MIC_DEVICE_INDEX` in `main.py`.
- `PyAudio` can require extra system setup on Windows.
- This repo was sanitized for publishing, so secrets are loaded from environment variables instead of hardcoded values.

## Why it matters

This project shows multimodal experimentation beyond plain chat. It brings together speech input, voice output, and tool-like search behavior in a single prototype.
