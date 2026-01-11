import pyaudio

from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List, Optional, ClassVar

class Settings(BaseSettings):
    """
    Configuration management using Pydantic for the real-time transcription module.
    It loads settings from a .env file and provides validated, typed configuration
    for the application.
    """

    # Wake Word Configuration
    WAKE_WORD_MODEL_PATH: Optional[str] = Field(
        None,
        description="Path to the Porcupine wake word model file (.ppn).",
    )
    WAKE_WORD_SENSITIVITY: float = Field(
        0.5,
        description="Sensitivity for wake word detection (0.0 to 1.0).",
    )

    # Picovoice Porcupine Configuration
    PICOVOICE_ACCESS_KEY: str = Field(
        ...,
        description="Access key for Picovoice SDK.",
    )
    PICOVOICE_LIBRARY_PATH: Optional[str] = Field(
        None,
        description="Path to the Porcupine dynamic library file.",
    )
    PICOVOICE_MODEL_PATH: Optional[str] = Field(
        None,
        description="Path to the Porcupine model file.",
    )

    # Sleep Word Configuration
    SLEEP_WORD: str = Field(
        "bye",
        description="The word that stops the transcription.",
    )

    # Audio Configuration
    INPUT_DEVICE_INDEX: Optional[int] = Field(
        None,
        description="Index of the audio input device to use.",
    )
    SAMPLE_RATE: int = Field(
        16000,
        description="Audio sample rate in Hz.",
    )
    CHUNK_SIZE: int = Field(
        512,
        description="Number of audio frames per buffer.",
    )
    AUDIO_FORMAT: ClassVar[int] = pyaudio.paInt16

    # Transcription Engine Configuration
    STT_ENGINE: str = Field(
        "whisper",
        description="The speech-to-text engine to use ('whisper' or 'google')."
    )
    GOOGLE_APPLICATION_CREDENTIALS: Optional[str] = Field(
        None,
        description="Path to Google Cloud credentials file for Google STT."
    )
    WHISPER_MODEL_SIZE: str = Field(
        "base",
        description="Size of the Faster-Whisper model to use (e.g., 'tiny', 'base', 'small').",
    )
    WHISPER_DEVICE: str = Field(
        "cpu",
        description="Device to run the Whisper model on ('cpu' or 'cuda').",
    )
    WHISPER_COMPUTE_TYPE: str = Field(
        "int8",
        description="Compute type for the Whisper model (e.g., 'int8', 'float16').",
    )

    # State Management
    SILENCE_THRESHOLD_SECONDS: float = Field(
        2.0,
        description="Seconds of silence after which transcription is finalized.",
    )

    # Logging Configuration
    LOG_LEVEL: str = Field(
        "INFO",
        description="Logging level (e.g., 'DEBUG', 'INFO', 'WARNING').",
    )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"

# Instantiate the settings
settings = Settings()

