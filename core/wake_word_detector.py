import pvporcupine
import struct
from typing import List

from config.settings import settings
from utils.logger import logger

class WakeWordDetector:
    """
    Handles continuous wake/sleep word detection using the Porcupine engine.
    """

    def __init__(self, access_key: str, library_path: str, model_path: str, keyword_paths: List[str], sensitivities: List[float]):
        """
        Initializes the Porcupine wake word detector.

        :param access_key: Access key for Picovoice SDK.
        :param library_path: Path to the Porcupine dynamic library.
        :param model_path: Path to the Porcupine model file.
        :param keyword_paths: List of paths to keyword files (.ppn).
        :param sensitivities: List of sensitivities for each keyword.
        """
        try:
            self._porcupine = pvporcupine.create(
                access_key=access_key,
                library_path=library_path,
                model_path=model_path,
                keywords=['porcupine'], # Using a built-in keyword
                sensitivities=[0.7] # Using a higher sensitivity
            )
            self.frame_length = self._porcupine.frame_length
            logger.info("Porcupine wake word detector initialized.")
            logger.info(f"  - Porcupine Sample Rate: {self._porcupine.sample_rate}")
            logger.info(f"  - Porcupine Frame Length: {self._porcupine.frame_length}")
        except pvporcupine.PorcupineError as e:
            logger.error(f"Failed to initialize Porcupine: {e}")
            raise

    def process(self, audio_chunk: bytes) -> int:
        """
        Processes a chunk of audio data to detect a wake word.

        :param audio_chunk: A chunk of audio data in bytes.
        :return: The index of the detected keyword, or -1 if no keyword is detected.
        """
        try:
            pcm = struct.unpack_from("h" * self.frame_length, audio_chunk)
            return self._porcupine.process(pcm)
        except struct.error:
            # This can happen if the audio chunk is not the correct size.
            # The main module's buffering should prevent this.
            return -1

    def delete(self):
        """
        Releases resources used by the Porcupine engine.
        """
        if self._porcupine is not None:
            self._porcupine.delete()
            logger.info("Porcupine resources released.")

