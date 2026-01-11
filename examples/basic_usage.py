import asyncio
from module.transcription_module import TranscriptionModule
from utils.logger import logger

async def run_basic_demo():
    """
    A basic example demonstrating how to import and run the TranscriptionModule.
    """
    logger.info("Initializing the Transcription Module for a basic usage example.")
    
    # 1. Create an instance of the module
    transcription_module = TranscriptionModule()

    try:
        # 2. Start the module's main loop
        # It will begin listening for the wake word.
        logger.info("Starting the module. Say the wake word to begin transcription.")
        await transcription_module.run()

    except KeyboardInterrupt:
        logger.info("Demo interrupted by user.")
    except Exception as e:
        logger.error(f"An error occurred during the demo: {e}")
    finally:
        # 3. Ensure the module is stopped gracefully
        logger.info("Stopping the module.")
        transcription_module.stop()
        logger.info("Module has been shut down.")

if __name__ == "__main__":
    # To run this example, ensure your .env file is correctly configured.
    # See the main README.md for setup instructions.
    asyncio.run(run_basic_demo())
