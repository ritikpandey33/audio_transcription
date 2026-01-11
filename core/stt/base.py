from abc import ABC, abstractmethod
import numpy as np

class STTEngine(ABC):
    """
    Abstract base class defining the interface for a speech-to-text engine.
    """

    @abstractmethod
    def transcribe(self, audio_buffer: np.ndarray) -> str:
        """
        Transcribes an audio buffer and returns the recognized text.

        :param audio_buffer: A NumPy array containing the audio data.
        :return: The transcribed text as a string.
        """
        pass
