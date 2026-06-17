import gdown
import pandas as pd
import os

FILE_PATH = "data/candidates.jsonl"

def load_data():
    os.makedirs("data", exist_ok=True)

    # if file already exists locally
    if os.path.exists(FILE_PATH):
        return pd.read_json(FILE_PATH, lines=True)

    # correct Google Drive download link
    file_id = "1YJxUWh4rbugoZ1s7Ppv6eTw7Hj2zKrvR"
    url = f"https://drive.google.com/uc?id={file_id}"

    gdown.download(url, FILE_PATH, quiet=False)

    return pd.read_json(FILE_PATH, lines=True)