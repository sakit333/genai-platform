import os
from dotenv import load_dotenv

load_dotenv()

class Settings:

    OLLAMA_URL = os.getenv("OLLAMA_URL")
    MODEL_NAME = os.getenv("MODEL_NAME")
    GENERATED_FOLDER = os.getenv("GENERATED_FOLDER")

settings = Settings()