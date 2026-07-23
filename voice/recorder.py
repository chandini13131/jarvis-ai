import sounddevice as sd
from scipy.io.wavfile import write
import os

# Settings
SAMPLE_RATE = 44100
DURATION = 5
TOTAL_SAMPLES = 10

# Create folder if it doesn't exist
os.makedirs("data/voices", exist_ok=True)

print("=" * 50)
print("       JARVIS VOICE ENROLLMENT")
print("=" * 50)
print(f"You will record {TOTAL_SAMPLES} voice samples.")
print("Each recording lasts 5 seconds.")
input("\nPress Enter to begin...")

for i in range(1, TOTAL_SAMPLES + 1):

    print(f"\nRecording {i}/{TOTAL_SAMPLES}")
    print("Speak clearly after the countdown...")

    sd.sleep(3000)

    print("🎤 Recording...")

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    filename = f"data/voices/chandini_{i:02d}.wav"

    write(filename, SAMPLE_RATE, audio)

    print(f"✅ Saved: {filename}")

print("\n🎉 Voice enrollment completed successfully!")