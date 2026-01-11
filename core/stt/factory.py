from config.settings import settings
from core.stt.base import STTEngine
from utils.logger import logger

def get_stt_engine() -> STTEngine:
    """
    Factory function to create and return an instance of the configured STT engine.
    """
    engine_name = settings.STT_ENGINE.lower()
    logger.info(f"Initializing STT engine: {engine_name}")

    if engine_name == "whisper":
        from .whisper import WhisperSTTEngine
        return WhisperSTTEngine()
    elif engine_name == "google":
        from .google import GoogleSTTEngine
        return GoogleSTTEngine()
    else:
        raise ValueError(f"Unsupported STT engine: {engine_name}")
