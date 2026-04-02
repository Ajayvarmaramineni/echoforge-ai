# EchoForge AI

<div align="center">

# 🎙️ EchoForge AI  
### Assistant-style Voice System powered by XTTS v2

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-2.x-ee4c2c?logo=pytorch)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi)
![Status](https://img.shields.io/badge/Status-Production--Ready-success)
![License](https://img.shields.io/badge/License-MIT-black)

</div>

---

## 🚀 Overview

**EchoForge AI** is a production-grade voice system designed to generate a **consistent assistant-style voice** using XTTS v2.

Instead of training a custom model, this system:
- Uses a **pretrained XTTS engine**
- Locks identity using a **reference voice**
- Controls tone via **fine-tuned inference parameters**

👉 Result: Stable, natural, assistant-like voice (Jarvis-style behavior)

---

## 🧠 Core Idea (IMPORTANT)

> The model does NOT store your voice.

| Component | Purpose |
|----------|--------|
| `model.pth` | Speech generation engine |
| `config.json` | Model architecture |
| `vocab.json` | Tokenizer |
| `speakers_xtts.pth` | Speaker embeddings |
| `primary_voice.wav` | 🔥 Defines your voice |

---

## 🎙️ Voice Architecture

```
Text Input
   ↓
XTTS Model
   ↓
Conditioning (Reference Voice)
   ↓
Generated Speech
```

---

## 📁 Project Structure

```
echoforge-ai/
├── app/
│   ├── __init__.py
│   └── main.py              # FastAPI server
├── scripts/
│   └── generate_sample.py  # Test script
├── voices/
│   └── primary_voice.wav   # Voice identity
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

## ⚡ Setup

```bash
git clone https://github.com/Ajayvarmaramineni/echoforge-ai.git
cd echoforge-ai
pip install -r requirements.txt
```

---

## ▶️ Run API

```bash
uvicorn app.main:app --reload
```

Open:
```
http://127.0.0.1:8000
```

---

## 🔊 API Usage

### Endpoint
```
POST /speak
```

### Example

```bash
curl -X POST "http://127.0.0.1:8000/speak" \
-H "Content-Type: application/json" \
-d '{"text":"Good evening. All systems are fully operational."}' \
--output response.wav
```

---

## 🧪 Generate Sample Audio

```bash
python scripts/generate_sample.py
```

Output:
```
outputs/sample.wav
```

---

## 🎯 What Makes This Different

- ❌ No training required  
- ✅ Works with small datasets  
- ✅ Consistent voice identity  
- ✅ Production-ready API  
- ✅ Easily integratable  

---

## 📦 Large Files Handling

This project uses **Git LFS**:

```bash
git lfs install
git lfs track "xtts_model/model.pth"
git lfs track "xtts_model/speakers_xtts.pth"
```

---

## ⚠️ Important Notes

- Voice quality depends on `primary_voice.wav`
- Never use generated audio as reference (causes drift)
- Keep reference audio clean and stable

---

## 🔮 Future Improvements

- Real-time streaming
- Web UI
- Multi-voice switching
- ONNX optimization

---

## 📜 License

MIT License

---

## 💡 Final Insight

> XTTS gives you the voice engine  
> Your reference gives it personality  
