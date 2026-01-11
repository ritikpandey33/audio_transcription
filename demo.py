import asyncio
from module.transcription_module import TranscriptionModule
from utils.logger import logger

async def main():
    """
    Initializes and runs the transcription module.
    """
    module = TranscriptionModule()
    try:
        await module.run()
    except KeyboardInterrupt:
        logger.info("Interrupted by user.")
    finally:
        module.stop()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")
