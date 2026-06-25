from dotenv import load_dotenv
import os

# Wczytaj plik .env
load_dotenv()

# Konfiguracja projektu
PROJECT_ID = os.getenv("PROJECT_ID")
BUCKET_NAME = os.getenv("BUCKET_NAME")
CREDENTIALS_FILE = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
BASE_URL = os.getenv("BASE_URL")
DOWNLOAD_DIR = os.getenv("DOWNLOAD_DIR")