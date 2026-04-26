from dotenv import load_dotenv
import os
from pathlib import Path

# Get project root (doctor-patient-api-main)
BASE_DIR = Path(__file__).resolve().parents[2]

# Load .env from root
load_dotenv(BASE_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")

print("DEBUG DATABASE_URL =", DATABASE_URL)

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in .env file")