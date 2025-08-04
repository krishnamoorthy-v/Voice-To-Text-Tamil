import librosa
import soundfile as sf


def audio_info(audio):
    # Audio information
    audio, sr = librosa.load(audio, sr=None, mono=False)
    print(f"Sample Rate: {sr}")
    print(f"Number of Channels: {1 if len(audio.shape) == 1 else audio.shape[0]}")
    print(f"Duration (seconds): {librosa.get_duration(y=audio, sr=sr)}")
    print(f"Audio Shape: {audio.shape}")