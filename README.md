# Speech Transcription Module

## Overview
This project is a real-time, wake-word-activated speech-to-text transcription module. It continuously listens for a wake word (e.g., "Hi"), and upon detection, it starts transcribing audio in real-time. Transcription stops when a sleep word (e.g., "Bye") is spoken.

The module is designed to be lightweight, efficient, and reusable, making it suitable for integration into other applications, including mobile apps (e.g., React Native).

## Features
- **Wake Word Activation**: Uses the Porcupine engine for efficient, on-device wake word detection.
- **Real-Time STT**: Employs the Faster-Whisper library for fast and accurate speech-to-text transcription.
- **Sleep Word Deactivation**: Transcription can be stopped by saying a configurable sleep word.
- **Modular Architecture**: The code is structured into logical components (audio capture, wake word detection, transcription, state management) for clarity and reusability.
- **Asynchronous Design**: Built with `asyncio` for efficient handling of I/O operations.
- **Configurable**: All key parameters (wake/sleep words, audio settings, model sizes) can be configured via a `.env` file.

## Installation

### Prerequisites
- Python 3.9+
- A Picovoice Access Key for Porcupine wake word detection. You can get one for free from the [Picovoice Console](https://console.picovoice.ai/).
- A Porcupine keyword file (`.ppn`) for your desired wake word. You can create custom ones in the Picovoice Console.

### Steps
1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd speech-transcription-module
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the environment:**
   - Rename `.env.example` to `.env`.
   - Open the `.env` file and add your `PICOVOICE_ACCESS_KEY`.
   - Update `WAKE_WORD_MODEL_PATH` with the absolute path to your wake word's `.ppn` file.
   - (Optional) Adjust other settings like `INPUT_DEVICE_INDEX` if needed. You can find your device index by running `python -m sounddevice`.

## Quick Start
To run the module, simply execute the `demo.py` script:
```bash
python demo.py
```
The application will start and log its status to the console. It will be in the `LISTENING_FOR_WAKE_WORD` state. Say your wake word ("Hi") to start transcribing, and say the sleep word ("Bye") to stop.

## Architecture
The module is composed of several core components:
- **`AudioCapture`**: Handles capturing audio from the microphone.
- **`WakeWordDetector`**: Listens for the wake word in the audio stream using Porcupine.
- **`TranscriptionEngine`**: Transcribes the audio stream using Faster-Whisper.
- **`StateManager`**: Manages the state of the application (e.g., `IDLE`, `TRANSCRIBING`).
- **`TranscriptionModule`**: The main public API that orchestrates all the components.

## React Native Integration
While this project does not include a full React Native application, the `TranscriptionModule` is designed to be reusable. To integrate it, you would typically:
1.  **Expose the module**: Use a Python-to-mobile bridge like [Chaquopy](https://chaquo.com/chaquopy/) (for Android) or PyMobile (for iOS) to expose the `TranscriptionModule`'s methods (`run`, `stop`) to your mobile application.
2.  **Handle Events**: Implement a callback or event system to send transcriptions from the Python module back to the React Native frontend in real-time.
3.  **Manage Permissions**: Ensure your mobile app has the necessary permissions for microphone access.
