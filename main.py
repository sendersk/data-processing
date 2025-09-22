import os
import logging
import pandas as pd
from dotenv import load_dotenv
from utils import is_valid_firstname, is_valid_lastname, is_valid_email, is_valid_country_code

# Load environment variables from a .env file into the system environment
load_dotenv()

# Get the data, logs and reports directory paths from environment variables
DATA_DIR = os.getenv("DATA_DIR")
LOGS_DIR = os.getenv("LOGS_DIR")
REPORTS_DIR = os.getenv("REPORTS_DIR")

# Ensure the logs and reports directories exists
os.makedirs(LOGS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

# Configure logging settings
log_file_path = os.path.join(LOGS_DIR, "process.log")
logging.basicConfig(
    filename=log_file_path, # Log file path
    level=logging.INFO, # Log messages with INFO lever or higher
    format="%(asctime)s - %(levelname)s - %(message)s" # Log format with timestamp, level, and message
)

# Loop through all files in the data directory
for filename in os.listdir(DATA_DIR):
    # Only process files with a .csv extension
    if filename.endswith(".csv"):
        # Construct full file path
        file_path = os.path.join(DATA_DIR, filename)
        try:
            # Load CSV
            df = pd.read_csv(file_path)
            logging.info(f"Loaded {filename} with {len(df)} rows")
            # Print success message
            print(f"Loaded {filename}, {len(df)} rows")

            # Apply validation functions
            df["valid_firstname"] = df["first_name"].apply(is_valid_firstname)
            df["valid_lastname"] = df["last_name"].apply(is_valid_lastname)
            df["valid_email"] = df["email"].apply(is_valid_email)
            df["valid_country_code"] = df["country_code"].apply(is_valid_country_code)

            # Identify invalid rows
            invalid_rows = df[
                (~df["valid_firstname"]) |
                (~df["valid_lastname"]) |
                (~df["valid_email"]) |
                (~df["valid_country_code"])
            ]

            if not invalid_rows.empty:
                # Save invalid rows to a CSV in the reports directory
                report_file = os.path.join(REPORTS_DIR, f"invalid_{filename}")
                invalid_rows.to_csv(report_file, index=False)
                logging.info(f"{len(invalid_rows)} invalid rows found in {filename}. Saved to {report_file}")
                print(f"{len(invalid_rows)} invalid rows found. Saved to {report_file}")
            else:
                logging.info(f"No invalid rows found in {filename}")
                print(f"No invalid rows found in {filename}")

        except Exception as e:
            # If reading fails , print an error message with the exception
            logging.error(f"Error processing {filename}: {e}")
            print(f"Problem with file {filename}: {e}")
