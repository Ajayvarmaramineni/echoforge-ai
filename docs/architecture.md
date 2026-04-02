# EchoForge AI Architecture

```text
User Text
   |
   v
FastAPI Backend
   |
   v
Load XTTS Model Once
   |
   v
Load primary_voice.wav
   |
   v
Compute Conditioning Latents Once
   |
   v
Reuse Cached Latents
   |
   v
Generate WAV Output
   |
   v
Assistant Playback
```
