from fastapi import FastAPI, UploadFile, File
import nemo.collections.asr as nemo_asr
import io
import soundfile as sf
from pydub import AudioSegment  # For audio format conversion
import numpy as np
from model import model_path_asr
from infoExtraction import audio_info
import torch
app = FastAPI()

# Load the model globally to avoid reloading on each request
try:
    device = torch.device("cpu")
    model = nemo_asr.models.EncDecCTCModel.restore_from(restore_path=model_path_asr,  map_location=device)
    model.cur_decoder = "ctc"
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")

def convert_audio_to_wav(file: UploadFile):
    """Convert various audio formats to WAV with a consistent sample rate."""
    try:
        audio_data = file.file.read()
        audio_io = io.BytesIO(audio_data)
        
        # Use pydub to handle different audio formats
        audio = AudioSegment.from_file(audio_io)
        
        # Convert to mono and set sample rate to 16k if necessary
        audio = audio.set_frame_rate(16000).set_channels(1)
        
        # Export to a BytesIO object as WAV
        wav_io = io.BytesIO()
        audio.export(wav_io, format="wav")
        wav_io.seek(0)
        
        return wav_io
    except Exception as e:
        raise RuntimeError(f"Audio conversion failed: {str(e)}")

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        # Convert uploaded file to WAV format with 16k sample rate
        try:
            wav_io = convert_audio_to_wav(file)
            audio, sample_rate = sf.read(wav_io, dtype='float32')
            # print(f"Audio loaded: Sample rate = {sample_rate}, Data length = {len(audio)}")
            audio_info(audio)
        except Exception as e:
            return {"error": f"Audio processing failed: {str(e)}"}

        # Ensure the audio is in float32 format and not empty
        if audio.size == 0:
            return {"error": "Audio file is empty or corrupted"}
        
        if audio.dtype != np.float32:
            audio = audio.astype(np.float32)

        # Transcribe the audio
        try:
            ctc_text = model.transcribe([audio], batch_size=1, logprobs=False, language_id='ta')[0]
            return {"transcription": ctc_text}
        except Exception as e:
            return {"error": f"Transcription failed: {str(e)}"}

    except Exception as e:
        return {"error": f"File processing failed: {str(e)}"}
