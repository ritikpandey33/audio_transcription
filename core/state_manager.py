import asyncio
from enum import Enum, auto

class AppState(Enum):
    """
    Defines the possible states of the transcription module.
    """
    IDLE = auto()
    LISTENING_FOR_WAKE_WORD = auto()
    TRANSCRIBING = auto()
    STOPPING = auto()

class StateManager:
    """
    Manages the application's state and provides thread-safe transitions.
    """

    def __init__(self):
        self._state = AppState.IDLE
        self._state_changed = asyncio.Event()

    @property
    def current_state(self) -> AppState:
        """
        Returns the current state.
        """
        return self._state

    async def change_state(self, new_state: AppState):
        """
        Changes the current state and notifies listeners.
        """
        if self._state != new_state:
            self._state = new_state
            self._state_changed.set()
            self._state_changed.clear()

    async def wait_for_state_change(self):
        """
        Waits until the state changes.
        """
        await self._state_changed.wait()

    def is_idle(self) -> bool:
        return self._state == AppState.IDLE

    def is_listening(self) -> bool:
        return self._state == AppState.LISTENING_FOR_WAKE_WORD

    def is_transcribing(self) -> bool:
        return self._state == AppState.TRANSCRIBING

    def is_stopping(self) -> bool:
        return self._state == AppState.STOPPING
