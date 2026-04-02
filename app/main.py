import re
from pathlib import Path

import torch
import torchaudio
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel

from TTS.tts.configs.xtts_config import XttsConfig
from TTS.tts.models.xtts import Xtts


# ── Paths ─────────────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "xtts_model"
VOICE_PATH = BASE_DIR / "voices" / "primary_voice.wav"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

SAMPLE_RATE = 24000
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


# ── Request schema ────────────────────────────────────────────────────────────
class SpeakRequest(BaseModel):
    text: str
    filename: str | None = "response.wav"


# ── FastAPI app ───────────────────────────────────────────────────────────────
app = FastAPI(
    title="EchoForge AI",
    description="Assistant-style XTTS backend using a fixed reference voice.",
    version="1.0.0",
)


# ── Global cached objects ─────────────────────────────────────────────────────
model: Xtts | None = None
gpt_cond_latent = None
speaker_embedding = None


# ── Helpers ───────────────────────────────────────────────────────────────────
def validate_required_files() -> None:
    required = [
        MODEL_DIR / "config.json",
        MODEL_DIR / "model.pth",
        MODEL_DIR / "vocab.json",
        MODEL_DIR / "speakers_xtts.pth",
        VOICE_PATH,
    ]
    missing = [str(p) for p in required if not p.exists()]
    if missing:
        raise FileNotFoundError(f"Missing required files: {missing}")


def load_xtts_model() -> tuple[Xtts, torch.Tensor, torch.Tensor]:
    validate_required_files()

    config = XttsConfig()
    config.load_json(str(MODEL_DIR / "config.json"))

    xtts = Xtts.init_from_config(config)
    xtts.load_checkpoint(
        config,
        checkpoint_path=str(MODEL_DIR / "model.pth"),
        vocab_path=str(MODEL_DIR / "vocab.json"),
        speaker_file_path=str(MODEL_DIR / "speakers_xtts.pth"),
        use_deepspeed=False,
    )

    if DEVICE == "cuda":
        xtts.cuda()

    latents, embedding = xtts.get_conditioning_latents(
        audio_path=[str(VOICE_PATH)],
        max_ref_length=10,
        gpt_cond_len=8,
        gpt_cond_chunk_len=6,
    )

    return xtts, latents, embedding


def split_sentences(text: str) -> list[str]:
    chunks = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    return chunks or [text.strip()]


def synthesize_text(text: str, out_path: Path) -> Path:
    global model, gpt_cond_latent, speaker_embedding

    if model is None or gpt_cond_latent is None or speaker_embedding is None:
        raise RuntimeError("Model is not loaded")

    chunks = split_sentences(text)
    silence = torch.zeros(int(SAMPLE_RATE * 0.16), dtype=torch.float32)
    all_wavs: list[torch.Tensor] = []

    for chunk in chunks:
        out = model.inference(
            text=chunk,
            language="en",
            gpt_cond_latent=gpt_cond_latent,
            speaker_embedding=speaker_embedding,
            temperature=0.18,
            top_k=15,
            top_p=0.55,
            repetition_penalty=7.0,
            length_penalty=1.0,
            speed=1.03,
            enable_text_splitting=False,
        )

        wav = torch.tensor(out["wav"], dtype=torch.float32)
        wav = wav / (wav.abs().max() + 1e-8)

        all_wavs.append(wav)
        all_wavs.append(silence)

    final_wav = torch.cat(all_wavs[:-1]).unsqueeze(0)
    torchaudio.save(str(out_path), final_wav.cpu(), SAMPLE_RATE)

    return out_path


# ── Startup ───────────────────────────────────────────────────────────────────
@app.on_event("startup")
def startup_event() -> None:
    global model, gpt_cond_latent, speaker_embedding
    model, gpt_cond_latent, speaker_embedding = load_xtts_model()


# ── Routes ────────────────────────────────────────────────────────────────────
@app.get("/")
def root() -> dict:
    return {
        "project": "EchoForge AI",
        "status": "running",
        "device": DEVICE,
        "voice_reference": VOICE_PATH.name,
    }


@app.get("/health")
def health() -> dict:
    return {
        "ok": True,
        "model_loaded": model is not None,
        "device": DEVICE,
    }


@app.get("/info")
def info() -> JSONResponse:
    return JSONResponse(
        {
            "project": "EchoForge AI",
            "model_dir": str(MODEL_DIR),
            "voice_path": str(VOICE_PATH),
            "output_dir": str(OUTPUT_DIR),
            "device": DEVICE,
        }
    )


@app.post("/speak")
def speak(payload: SpeakRequest):
    text = payload.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    safe_name = Path(payload.filename or "response.wav").name
    if not safe_name.lower().endswith(".wav"):
        safe_name += ".wav"

    out_path = OUTPUT_DIR / safe_name
    synthesize_text(text, out_path)

    return FileResponse(
        path=str(out_path),
        media_type="audio/wav",
        filename=safe_name,
    )
