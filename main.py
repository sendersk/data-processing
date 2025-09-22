import logging
import os
import pandas as pd

logging.basicConfig(
    filename="logs/process.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)