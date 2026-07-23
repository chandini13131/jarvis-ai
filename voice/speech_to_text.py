import whisper
import sounddevice as sd
from scipy.io.wavfile import write
import os

# Create data folder
os.makedirs("data", exist_ok=True)

print("Loading Whisper AI...")
model = whisper.load_model("small")   # You can use "base" if you prefer


def get_command():
    duration = 7
    sample_rate = 16000

    print("\nSpeak after the countdown...")
    print("3...")
    print("2...")
    print("1...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    audio_path = "data/command.wav"
    write(audio_path, sample_rate, recording)

    print("\nProcessing...")

    result = model.transcribe(
        audio_path,
        language="en",
        fp16=False
    )

    text = result["text"].strip()

    print("\n==============================")
    print("You said:")
    print(text)
    print("==============================")

    return text


# Run only if this file is executed directly
if __name__ == "__main__":
    get_command()