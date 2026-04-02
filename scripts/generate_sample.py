from pathlib import Path

from app.main import startup_event, synthesize_text

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "sample.wav"

if __name__ == "__main__":
    startup_event()
    synthesize_text(
        "Good evening. All systems are fully operational. I am ready for your next instruction.",
        OUTPUT_FILE,
    )
    print(f"Saved -> {OUTPUT_FILE}")
