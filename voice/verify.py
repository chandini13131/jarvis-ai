from speechbrain.inference.speaker import EncoderClassifier
import torch
import torchaudio
import sounddevice as sd
from scipy.io.wavfile import write
import os

MODEL_DIR = "pretrained_models/spkrec-ecapa-voxceleb"
PROFILE_PATH = "data/profile/chandini_voice.pt"
TEST_FILE = "data/test_voice.wav"

print("Loading AI model...")

classifier = EncoderClassifier.from_hparams(
    source="speechbrain/spkrec-ecapa-voxceleb",
    savedir=MODEL_DIR
)

# Record voice
duration = 5
sample_rate = 16000

print("\nSpeak after the countdown...")
print("3...")
print("2...")
print("1...")

recording = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="float32"
)

sd.wait()

write(TEST_FILE, sample_rate, recording)

print("Voice recorded.\n")

# Load recorded audio
signal, sr = torchaudio.load(TEST_FILE)

if signal.shape[0] > 1:
    signal = signal.mean(dim=0, keepdim=True)

if sr != 16000:
    resampler = torchaudio.transforms.Resample(sr, 16000)
    signal = resampler(signal)

# Create embedding
new_embedding = classifier.encode_batch(signal)

# Load saved profile
saved_embedding = torch.load(PROFILE_PATH)

# Compare
score = torch.nn.functional.cosine_similarity(
    new_embedding.flatten(),
    saved_embedding.flatten(),
    dim=0
)

print(f"Voice Similarity : {score.item():.4f}")

THRESHOLD = 0.50

if score >= THRESHOLD:
    print("\n✅ Welcome back, Chandini!")
else:
    print("\n❌ Access Denied")