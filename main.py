import logging
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = os.getenv("DATA_DIR")
LOGS_DIR = os.getenv("LOGS_DIR")

logging.basicConfig(
    filename="logs/process.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

for filename in os.listdir(DATA_DIR):
    if filename.endswith(".csv"):
        file_path = os.path.join(DATA_DIR, filename)
        try:
            df = pd.read_csv(file_path)
            print(f"✅ Loaded {filename}, {len(df)} lines")
        except Exception as e:
            print(f"❌ Problem with file {filename}: {e}")
