<div align="center">

# 🎙️ EchoForge AI

**Assistant-style voice synthesis powered by XTTS v2 and FastAPI**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.2%2B-ee4c2c?logo=pytorch&logoColor=white)
![Coqui XTTS](https://img.shields.io/badge/TTS-Coqui%20XTTS%20v2-purple)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-GPU%20%2F%20CPU-success)
![Status](https://img.shields.io/badge/Status-Production--Ready-success)
![License](https://img.shields.io/badge/License-MIT-black)

</div>

---

## 🚀 Overview

EchoForge AI is a self-hosted voice synthesis backend. It uses the **Coqui XTTS v2** model to clone and consistently reproduce an assistant-style voice from a single short WAV reference clip — no training required.

Key properties:
- Fixed reference voice → consistent identity across all requests
- Sentence-aware synthesis with silence padding between chunks
- Automatic GPU/CPU detection
- REST API ready for local or network deployment

---

## 🧠 Core Idea

> The model does NOT store your voice.

| Component | Purpose |
|---|---|
| `model.pth` | Speech generation engine |
| `config.json` | Model architecture |
| `vocab.json` | Tokenizer |
| `speakers_xtts.pth` | Speaker embeddings |
| `primary_voice.wav` | 🔥 Defines your voice identity |

---

## How It Works

```
POST /speak  { "text": "..." }
       │
       ▼
  Split into sentences
       │
       ▼
  XTTS v2 inference (GPU or CPU)
  using cached conditioning latents
  from voices/primary_voice.wav
       │
       ▼
  Concatenate + normalize audio
       │
       ▼
  Return audio/wav file stream
```

On startup, the model and voice conditioning latents are loaded once and cached in memory for low-latency subsequent requests.

---

## 📁 Project Structure

```
echoforge-ai/
├── app/
│   ├── __init__.py
│   └── main.py              # FastAPI app — model loading, /speak endpoint
├── scripts/
│   └── generate_sample.py   # CLI script to synthesize a test phrase
├── voices/
│   └── primary_voice.wav    # Reference voice clip (tracked via Git LFS)
├── xtts_model/              # XTTS v2 model files (see Setup below)
│   ├── config.json          # Model architecture config (tracked in Git)
│   ├── vocab.json           # Tokenizer vocab (tracked in Git)
│   ├── model.pth            # ⚠ NOT in Git — download manually
│   └── speakers_xtts.pth    # ⚠ NOT in Git — download manually
├── outputs/                 # Generated WAV files saved here at runtime
│   └── .gitkeep
├── docs/
│   └── architecture.md
├── notebooks/
│   └── .gitkeep
├── requirements.txt
├── .gitignore
├── .gitattributes           # Git LFS rules for voice assets
└── LICENSE
```

> **`voices/primary_voice.wav`** is tracked with Git LFS. Run `git lfs install` once before cloning.
>
> **`xtts_model/model.pth`** and **`xtts_model/speakers_xtts.pth`** are too large for Git. Download them manually (see Setup step 3).

---

## ⚡ Quick Start

### Prerequisites

- Python 3.10+
- pip
- *(Optional but strongly recommended)* CUDA-capable GPU

---

### 1 — Clone the repo

```bash
git lfs install   # required to pull voices/primary_voice.wav via LFS
git clone https://github.com/Ajayvarmaramineni/echoforge-ai.git
cd echoforge-ai
```

---

### 2 — Install dependencies

**GPU (CUDA 12.1) — recommended:**
```bash
pip install torch==2.5.1+cu121 torchaudio==2.5.1+cu121 \
    --index-url https://download.pytorch.org/whl/cu121
pip install -r requirements.txt
```

**CPU only (slower, no GPU needed):**
```bash
pip install torch==2.5.1 torchaudio==2.5.1
pip install -r requirements.txt
```

---

### 3 — Download XTTS v2 model files

The two large binary files are not stored in Git. Download them from the official Coqui XTTS v2 release on HuggingFace:

**Model files source:** https://huggingface.co/coqui/XTTS-v2

Place the downloaded files at exactly these paths:

```
xtts_model/
├── config.json          ← already in repo (tracked by Git)
├── vocab.json           ← already in repo (tracked by Git)
├── model.pth            ← download from HuggingFace ⬇
└── speakers_xtts.pth    ← download from HuggingFace ⬇
```

Using the HuggingFace CLI:
```bash
pip install huggingface_hub
python - <<'EOF'
from huggingface_hub import hf_hub_download
import shutil, pathlib

dst = pathlib.Path("xtts_model")
dst.mkdir(exist_ok=True)

for fname in ["model.pth", "speakers_xtts.pth"]:
    src = hf_hub_download(repo_id="coqui/XTTS-v2", filename=fname)
    shutil.copy(src, dst / fname)
    print(f"Downloaded {fname}")
EOF
```

---

### 4 — Add your reference voice

Place a clean 5–15 second WAV recording of the target voice at:

```
voices/primary_voice.wav
```

Requirements: 16 kHz or higher sample rate, mono or stereo, minimal background noise.

> The repo already includes a sample `primary_voice.wav` via Git LFS if you cloned with `git lfs install`.

---

### 5 — Start the API server

```bash
uvicorn app.main:app --reload
```

The server starts at `http://127.0.0.1:8000`. On first launch it loads and caches the model — allow 10–30 seconds on GPU, longer on CPU.

---

## 🔊 API Reference

### `GET /`

Health + status check.

**Response:**
```json
{
  "project": "EchoForge AI",
  "status": "running",
  "device": "cuda",
  "voice_reference": "primary_voice.wav"
}
```

---

### `GET /health`

Lightweight readiness probe.

**Response:**
```json
{
  "ok": true,
  "model_loaded": true,
  "device": "cuda"
}
```

---

### `GET /info`

Returns resolved filesystem paths for debugging.

**Response:**
```json
{
  "project": "EchoForge AI",
  "model_dir": "/path/to/echoforge-ai/xtts_model",
  "voice_path": "/path/to/echoforge-ai/voices/primary_voice.wav",
  "output_dir": "/path/to/echoforge-ai/outputs",
  "device": "cuda"
}
```

---

### `POST /speak`

Synthesize speech from text.

**Request body:**
```json
{
  "text": "Good evening. All systems are fully operational.",
  "filename": "response.wav"
}
```

| Field | Type | Required | Description |
|---|---|---|---|
| `text` | string | ✅ | Text to synthesize. Can be multiple sentences. |
| `filename` | string | ❌ | Output filename. Defaults to `response.wav`. Must end in `.wav`. |

**Response:** Binary `audio/wav` stream. The file is also saved to `outputs/<filename>` on the server.

**cURL example — save to file:**
```bash
curl -X POST "http://127.0.0.1:8000/speak" \
  -H "Content-Type: application/json" \
  -d '{"text": "Good evening. All systems are fully operational.", "filename": "response.wav"}' \
  --output response.wav
```

**Python example:**
```python
import requests

res = requests.post(
    "http://127.0.0.1:8000/speak",
    json={"text": "Hello, I am EchoForge.", "filename": "hello.wav"},
)
with open("hello.wav", "wb") as f:
    f.write(res.content)
```

---

## 🧪 Generate a Sample (Script)

To test synthesis without the API server:

```bash
python scripts/generate_sample.py
```

Synthesizes a fixed test phrase and saves the result to:

```
outputs/sample.wav
```

---

## 🎯 What Makes This Different

- ❌ No training required
- ✅ Works with a single reference clip
- ✅ Consistent voice identity across all requests
- ✅ Production-ready REST API
- ✅ GPU and CPU support

---

## Troubleshooting

### `FileNotFoundError: Missing required files: [...]`

The app checks for all five required assets on startup. Verify these paths all exist:

```
xtts_model/config.json        ← should be in Git already
xtts_model/vocab.json         ← should be in Git already
xtts_model/model.pth          ← must be downloaded from HuggingFace
xtts_model/speakers_xtts.pth  ← must be downloaded from HuggingFace
voices/primary_voice.wav      ← cloned via Git LFS, or add your own
```

---

### `voices/primary_voice.wav` is empty or 134 bytes

This means you cloned without Git LFS. Fix it:

```bash
git lfs install
git lfs pull
```

---

### `OutOfMemoryError` on GPU

XTTS v2 requires ~4–6 GB VRAM. If you hit OOM errors:
- Close other GPU processes
- Fall back to CPU by setting `CUDA_VISIBLE_DEVICES=""` before starting uvicorn

```bash
CUDA_VISIBLE_DEVICES="" uvicorn app.main:app --reload
```

---

### Model loads but audio sounds garbled or robotic

- Ensure `voices/primary_voice.wav` is clean — no background noise, reverb, or music
- Recommended: 10–15 seconds, 22 kHz+, single speaker
- Never use generated audio as reference (causes voice drift)
- Re-clone with `git lfs pull` to confirm the WAV file is not corrupted

---

### `ModuleNotFoundError: No module named 'TTS'`

```bash
pip install TTS==0.22.0
```

If you see a version conflict with `pydantic`, ensure you've installed `pydantic==2.11.1` first.

---

## Architecture

See [`docs/architecture.md`](docs/architecture.md) for a detailed request-flow diagram.

---

## Component Reference

| File | Role |
|---|---|
| `app/main.py` | FastAPI app: model loading, inference, all routes |
| `scripts/generate_sample.py` | Standalone CLI synthesis test |
| `xtts_model/config.json` | XTTS v2 model architecture config |
| `xtts_model/vocab.json` | BPE tokenizer vocabulary |
| `xtts_model/model.pth` | Pretrained XTTS v2 weights (~1.9 GB) |
| `xtts_model/speakers_xtts.pth` | Multi-speaker embedding bank (~80 MB) |
| `voices/primary_voice.wav` | Reference voice for conditioning |
| `outputs/` | Runtime output directory (gitignored) |

---

## 🔮 Future Improvements

- Streaming audio support (chunked HTTP response)
- Web UI
- Voice switching via API parameter
- ONNX export for CPU-optimized inference

---

## 📜 License

MIT — see [LICENSE](LICENSE).

---

## 💡 Final Insight

> XTTS gives you the voice engine.
> Your reference gives it personality.
> Control the model → Fix the reference → Tune the output.
