# pip install sounddevice soundfile
import sounddevice as sd, soundfile as sf
from pathlib import Path

SR = 16000                      # match Speech Commands
out_dir = Path("./"); out_dir.mkdir(parents=True, exist_ok=True)

def record_clip(path, seconds=1.0):
    audio = sd.rec(int(seconds * SR), samplerate=SR, channels=1, dtype="int16")
    sd.wait()                   # block until recording finishes
    sf.write(path, audio, SR, subtype="PCM_16")

# record 20 takes; press Enter before each one
for i in range(20):
    input(f"Take {i+1}/20: press Enter, then say 'hi'")
    record_clip(out_dir / f"morris_{i:04d}.wav")
