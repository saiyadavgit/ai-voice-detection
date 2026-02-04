# AI Voice Detection API

## Problem
AI-generated voices are increasing and it is hard to differentiate them from real human voices.

## Solution
This project provides an API that analyzes audio features and classifies voice samples as
AI-generated or Human-generated.

## Tech Stack
- Python
- FastAPI
- Librosa
- NumPy

## API Endpoint
POST /detect

## Request Format
```json
{
  "audio_base64": "BASE64_MP3_AUDIO",
  "language": "english"
}




{
  "classification": "AI-generated",
  "confidence": 0.82,
  "explanation": "Spectral inconsistencies detected"
}

## Supported Languages
- English
- Hindi
