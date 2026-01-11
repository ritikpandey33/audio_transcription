import asyncio
import numpy as np
import collections

from core.audio_capture import AudioCapture
from core.wake_word_detector import WakeWordDetector
from core.stt.factory import get_stt_engine
from core.state_manager import StateManager, AppState
from config.settings import settings
from utils.logger import logger
from utils.audio_utils import resample_audio

class TranscriptionModule:
    """
    The main public API for the real-time transcription module.
    Orchestrates audio capture, wake word detection, and transcription.
    """

    def __init__(self):
        self.state_manager = StateManager()
        self.audio_capture = AudioCapture()
        self.transcription_engine = get_stt_engine()
        self.wake_word_detector = self._initialize_wake_word_detector()
        self.audio_buffer = collections.deque()
        self._porcupine_buffer = bytearray()

    def _initialize_wake_word_detector(self):
        try:
            detector = WakeWordDetector(
                access_key=settings.PICOVOICE_ACCESS_KEY,
                library_path=settings.PICOVOICE_LIBRARY_PATH,
                model_path=settings.PICOVOICE_MODEL_PATH,
                keyword_paths=[settings.WAKE_WORD_MODEL_PATH],
                sensitivities=[settings.WAKE_WORD_SENSITIVITY]
            )
            logger.info(f"Porcupine Sample Rate: {detector._porcupine.sample_rate}")
            logger.info(f"Porcupine Frame Length: {detector._porcupine.frame_length}")
            return detector
        except Exception as e:
            logger.error(f"Failed to initialize WakeWordDetector: {e}")
            return None

    async def run(self):
        """
        Starts the transcription module and runs the main event loop.
        """
        if not self.wake_word_detector:
            logger.error("Cannot run module: Wake word detector not initialized.")
            return

        self.audio_capture.start()
        await self.state_manager.change_state(AppState.LISTENING_FOR_WAKE_WORD)
        logger.info("Module started. Listening for wake word...")

        porcupine_sample_rate = self.wake_word_detector._porcupine.sample_rate
        porcupine_frame_length = self.wake_word_detector._porcupine.frame_length
        
        try:
            async for audio_chunk in self.audio_capture.stream_audio():
                resampled_chunk = resample_audio(
                    audio_chunk,
                    input_rate=self.audio_capture.device_sample_rate,
                    output_rate=porcupine_sample_rate
                )

                if self.state_manager.is_listening():
                    self._porcupine_buffer.extend(resampled_chunk)

                    # Process in 512-frame chunks
                    while len(self._porcupine_buffer) >= porcupine_frame_length * 2: # 2 bytes per frame (int16)
                        frame_chunk = self._porcupine_buffer[:porcupine_frame_length * 2]
                        self._porcupine_buffer = self._porcupine_buffer[porcupine_frame_length * 2:]
                        
                        self._handle_listening_state(frame_chunk)

                elif self.state_manager.is_transcribing():
                    # Clear buffer when we start transcribing
                    self._porcupine_buffer = bytearray()
                    await self._handle_transcribing_state(resampled_chunk)
                
                elif self.state_manager.is_stopping():
                    break
        finally:
            self.stop()

    def _handle_listening_state(self, audio_chunk: bytes):
        """
        Processes audio for wake word detection.
        """
        keyword_index = self.wake_word_detector.process(audio_chunk)
        if keyword_index == 0:
            logger.info("Wake word detected! Starting transcription.")
            asyncio.create_task(self.state_manager.change_state(AppState.TRANSCRIBING))

    async def _handle_transcribing_state(self, audio_chunk: bytes):
        """
        Buffers and transcribes audio, checking for the sleep word.
        """
        self.audio_buffer.append(audio_chunk)
        
        buffer_duration = len(self.audio_buffer) * settings.CHUNK_SIZE / settings.SAMPLE_RATE
        if buffer_duration > settings.SILENCE_THRESHOLD_SECONDS:
            full_buffer = b"".join(list(self.audio_buffer))
            self.audio_buffer.clear()

            audio_np = np.frombuffer(full_buffer, dtype=np.int16).astype(np.float32) / 32768.0
            
            transcription = self.transcription_engine.transcribe(audio_np)
            if transcription:
                logger.info(f"Transcription: {transcription}")
                if settings.SLEEP_WORD.lower() in transcription.lower():
                    logger.info("Sleep word detected. Stopping transcription.")
                    await self.state_manager.change_state(AppState.LISTENING_FOR_WAKE_WORD)

    def stop(self):
        """
        Stops the module and cleans up resources.
        """
        logger.info("Stopping module...")
        if hasattr(self, 'state_manager'):
            asyncio.create_task(self.state_manager.change_state(AppState.STOPPING))
        
        if hasattr(self, 'audio_capture'):
            self.audio_capture.stop()

        if hasattr(self, 'wake_word_detector') and self.wake_word_detector:
            self.wake_word_detector.delete()