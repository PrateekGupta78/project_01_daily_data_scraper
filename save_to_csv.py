import csv
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "data", "daily_data.csv")

def save_data(data):
    print("Saving to:", FILE_PATH)
    
    file_exists = os.path.isfile(FILE_PATH)

    with open(FILE_PATH, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["date", "title", "price"])

        today = datetime.now().strftime("%Y-%m-%d")

        for item in data:
            writer.writerow([today, item["title"], item["price"]])