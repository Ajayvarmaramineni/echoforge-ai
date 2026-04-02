# EchoForge AI

<div align="center">

# EchoForge AI
**A refined assistant-style voice system built with XTTS v2 and iterative voice engineering**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.x-ee4c2c?logo=pytorch&logoColor=white)
![Coqui XTTS](https://img.shields.io/badge/TTS-Coqui%20XTTS-purple)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-GPU%20Ready-success)
![Status](https://img.shields.io/badge/Status-Production--Ready-success)
![License](https://img.shields.io/badge/License-MIT-black)

</div>

---

## Overview

**EchoForge AI** is a production-ready voice system built using **XTTS v2** that generates a consistent assistant-style voice using a **fixed reference audio**.

Instead of training a custom TTS model from scratch, this project uses:
- a pretrained XTTS engine
- a refined reference voice
- controlled inference parameters

This approach delivers high-quality, stable speech with minimal data.

---

## Final Voice System

The voice is defined by:

```bash
voices/primary_voice.wav
```

The XTTS model acts as the speech engine:

```bash
xtts_model/
├── model.pth
├── config.json
├── vocab.json
└── speakers_xtts.pth
```

### Runtime Logic

```
Text Input
   ↓
XTTS Model
   ↓
Reference Voice (primary_voice.wav)
   ↓
Generated Speech Output
```

---

## Project Structure

```bash
echoforge-ai/
├── app/
│   ├── __init__.py
│   └── main.py
├── scripts/
│   └── generate_sample.py
├── voices/
│   └── primary_voice.wav
├── xtts_model/
│   ├── model.pth
│   ├── config.json
│   ├── vocab.json
│   └── speakers_xtts.pth
├── outputs/
│   └── .gitkeep
├── docs/
│   └── architecture.md
├── notebooks/
│   └── .gitkeep
├── README.md
├── requirements.txt
├── .gitignore
├── .gitattributes
└── LICENSE
```

---

## Key Insight

**The voice is NOT stored inside the model.**

| Component | Purpose |
|----------|--------|
| model.pth | Speech generation engine |
| config.json | Model architecture |
| vocab.json | Tokenizer |
| speakers_xtts.pth | Speaker embeddings |
| primary_voice.wav | Voice identity |

---

## Setup

### 1. Clone repo

```bash
git clone https://github.com/YOUR_USERNAME/echoforge-ai.git
cd echoforge-ai
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add required files

Place these manually (not tracked in Git):

```
xtts_model/
  model.pth
  speakers_xtts.pth
```

---

## Run API

```bash
uvicorn app.main:app --reload
```

Open:
```
http://127.0.0.1:8000
```

---

## API Usage

### Generate speech

```bash
curl -X POST "http://127.0.0.1:8000/speak" \
-H "Content-Type: application/json" \
-d '{"text":"Good evening. All systems are fully operational."}' \
--output response.wav
```

---

## Generate Sample (Script)

```bash
python scripts/generate_sample.py
```

Output:
```
outputs/sample.wav
```

---

## Notes on Large Files

Large files like `model.pth` are handled using **Git LFS** or external storage.

```bash
git lfs track "xtts_model/model.pth"
git lfs track "xtts_model/speakers_xtts.pth"
```

---

## Why This Approach Works

- No need for heavy training
- Works with small datasets
- Stable voice across sentences
- Production-friendly architecture

---

## Future Improvements

- Streaming audio support
- Web UI interface
- Voice switching
- ONNX optimization (if feasible)

---

## License

MIT License

---

## Final Note

This project demonstrates a practical approach to building a **real assistant voice system** without complex training pipelines.

The key idea:
> Control the model → Fix the reference → Tune the output
