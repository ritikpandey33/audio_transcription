import numpy as np
from scipy.signal import resample_poly

def resample_audio(audio_chunk: bytes, input_rate: int, output_rate: int) -> bytes:
    """
    Resamples an audio chunk from an input rate to an output rate.

    :param audio_chunk: The audio data as bytes.
    :param input_rate: The original sample rate of the audio.
    :param output_rate: The target sample rate.
    :return: The resampled audio data as bytes.
    """
    if input_rate == output_rate:
        return audio_chunk

    # Convert bytes to numpy array
    audio_np = np.frombuffer(audio_chunk, dtype=np.int16)

    # Calculate resampling parameters
    up = output_rate
    down = input_rate
    
    # Resample
    resampled_np = resample_poly(audio_np, up, down)

    # Convert back to bytes
    return resampled_np.astype(np.int16).tobytes()
