from faster_whisper import WhisperModel
import numpy as np

from config.settings import settings
from utils.logger import logger
from core.stt.base import STTEngine

class WhisperSTTEngine(STTEngine):
    """
    An implementation of the STT engine using the Faster-Whisper library.
    """

    def __init__(self):
        """
        Initializes the transcription engine by loading the Whisper model.
        """
        try:
            self.model = WhisperModel(
                settings.WHISPER_MODEL_SIZE,
                device=settings.WHISPER_DEVICE,
                compute_type=settings.WHISPER_COMPUTE_TYPE
            )
            logger.info(f"Faster-Whisper model '{settings.WHISPER_MODEL_SIZE}' loaded.")
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {e}")
            raise

    def transcribe(self, audio_buffer: np.ndarray) -> str:
        """
        Transcribes a buffer of audio data using the Whisper model.

        :param audio_buffer: A NumPy array containing the audio data.
        :return: The transcribed text.
        """
        if audio_buffer.size == 0:
            return ""

        try:
            segments, _ = self.model.transcribe(audio_buffer, beam_size=5, vad_filter=True)
            transcription = " ".join(segment.text for segment in segments)
            return transcription.strip()
        except Exception as e:
            logger.error(f"Error during Whisper transcription: {e}")
            return ""
