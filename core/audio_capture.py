import sounddevice as sd
import asyncio
from typing import AsyncGenerator

from config.settings import settings
from utils.logger import logger

class AudioCapture:
    """
    Manages audio input streaming from the microphone using SoundDevice.
    This is used as a more reliable alternative to PyAudio on some systems.
    """

    def __init__(self):
        self._stream = None
        self.is_running = False
        self.device_sample_rate = self._get_device_sample_rate()

    def _get_device_sample_rate(self) -> int:
        """Gets the default sample rate of the selected input device."""
        try:
            device_info = sd.query_devices(settings.INPUT_DEVICE_INDEX, 'input')
            rate = int(device_info['default_samplerate'])
            logger.info(f"Found native sample rate for device {settings.INPUT_DEVICE_INDEX}: {rate} Hz")
            return rate
        except Exception as e:
            logger.error(f"Could not determine device sample rate: {e}. Falling back to configured rate.")
            return settings.SAMPLE_RATE

    def start(self):
        """Starts the audio stream."""
        if self.is_running:
            logger.warning("Audio stream is already running.")
            return

        try:
            logger.info(f"Attempting to open audio stream with sounddevice at {self.device_sample_rate} Hz.")
            self._stream = sd.InputStream(
                samplerate=self.device_sample_rate,
                device=settings.INPUT_DEVICE_INDEX,
                channels=1,
                dtype='int16',
                blocksize=settings.CHUNK_SIZE
            )
            self._stream.start()
            self.is_running = True
            logger.info("Audio stream started successfully with sounddevice.")
        except Exception as e:
            logger.error(f"Error opening sounddevice stream: {e}")
            raise

    async def stream_audio(self) -> AsyncGenerator[bytes, None]:
        """An asynchronous generator that yields chunks of audio data from the stream as bytes."""
        if not self.is_running or self._stream is None:
            raise RuntimeError("Audio stream is not running. Call start() first.")

        while self.is_running:
            try:
                # read() returns a numpy array and an overflow status
                data, overflowed = self._stream.read(self._stream.blocksize)
                if overflowed:
                    logger.warning("Audio buffer overflowed!")
                yield data.tobytes() # Convert numpy array to bytes
            except sd.PortAudioError as e:
                logger.error(f"PortAudioError reading from sounddevice stream: {e}")
                self.is_running = False
            except Exception as e:
                logger.error(f"Generic error reading from sounddevice stream: {e}")
                self.is_running = False
            
            # A small sleep is crucial to prevent the loop from hogging the CPU
            await asyncio.sleep(0.01)

    def stop(self):
        """Stops the audio stream and releases resources."""
        if not self.is_running or self._stream is None:
            return

        try:
            self._stream.stop()
            self._stream.close()
            self.is_running = False
            logger.info("Audio stream stopped.")
        except Exception as e:
            logger.error(f"Error stopping audio stream: {e}")

    def __del__(self):
        """Ensures resources are released when the object is destroyed."""
        self.stop()