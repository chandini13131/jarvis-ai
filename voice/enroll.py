from speechbrain.inference.speaker import EncoderClassifier
import torch
import torchaudio
import os

print("Loading AI model...")

classifier = EncoderClassifier.from_hparams(
    source="speechbrain/spkrec-ecapa-voxceleb",
    savedir="pretrained_models/spkrec-ecapa-voxceleb"
)

voice_folder = "data/voices"
embeddings = []

print("\nProcessing voice samples...\n")

for filename in sorted(os.listdir(voice_folder)):
    if filename.endswith(".wav"):

        path = os.path.join(voice_folder, filename)

        print(f"Processing {filename}")

        # Load audio using torchaudio
        signal, sample_rate = torchaudio.load(path)

        # Convert stereo to mono if needed
        if signal.shape[0] > 1:
            signal = signal.mean(dim=0, keepdim=True)

        # Resample to 16 kHz if needed
        if sample_rate != 16000:
            resampler = torchaudio.transforms.Resample(sample_rate, 16000)
            signal = resampler(signal)

        # Create voice embedding
        embedding = classifier.encode_batch(signal)

        embeddings.append(embedding)

# Average all recordings into one voice profile
voice_embedding = torch.mean(torch.stack(embeddings), dim=0)

os.makedirs("data/profile", exist_ok=True)

torch.save(
    voice_embedding,
    "data/profile/chandini_voice.pt"
)

print("\n✅ Voice profile created successfully!")
print("Saved to: data/profile/chandini_voice.pt")