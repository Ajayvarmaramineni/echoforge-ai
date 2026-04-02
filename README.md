# EchoForge AI

<div align="center">

## EchoForge AI
**Assistant-style voice system powered by XTTS v2**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-2.x-ee4c2c?logo=pytorch)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi)
![Status](https://img.shields.io/badge/Status-Production--Ready-success)
![License](https://img.shields.io/badge/License-MIT-black)

</div>

---

## 🚀 Overview

EchoForge AI is a production-ready assistant-style voice system built using XTTS v2.

It generates consistent, natural speech using:
- a pretrained XTTS model
- a fixed reference voice
- controlled inference parameters

---

## 🎙️ Voice System

Voice identity:
voices/primary_voice.wav

Model engine:
xtts_model/
- model.pth
- config.json
- vocab.json
- speakers_xtts.pth

Pipeline:
Text → XTTS → Reference Voice → Audio Output

---

## 📁 Structure

echoforge-ai/
- app/
- scripts/
- voices/
- xtts_model/
- outputs/
- docs/
- notebooks/
- README.md
- requirements.txt

---

## ⚡ Setup

git clone https://github.com/Ajayvarmaramineni/echoforge-ai.git
cd echoforge-ai
pip install -r requirements.txt

---

## ▶️ Run

uvicorn app.main:app --reload

---

## 🔊 API

POST /speak

Example:
curl -X POST http://127.0.0.1:8000/speak \
-H "Content-Type: application/json" \
-d '{"text":"All systems are operational."}' \
--output response.wav

---

## 🧪 Sample

python scripts/generate_sample.py

Output:
outputs/sample.wav

---

## 🧠 Key Idea

Voice ≠ Model

The model generates speech  
The reference defines the voice  

---

## 📦 Large Files

Uses Git LFS for:
- model.pth
- speakers_xtts.pth

---

## 📜 License

MIT License
