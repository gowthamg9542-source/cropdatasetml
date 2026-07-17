import os
import pandas as pd
from io import StringIO


class CultivationRecords:
    COLUMNS = [
        "Farmer Name",
        "Date",
        "Location",
        "Recommended Crop",
        "N",
        "P",
        "K",
        "Temperature",
        "Humidity",
        "Soil pH",
        "Rainfall",
        "Notes",
    ]

    def __init__(self, file_path="cultivation_records.csv"):
        self.file_path = os.path.join(os.path.dirname(__file__), file_path)
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.file_path):
            df = pd.DataFrame(columns=self.COLUMNS)
            df.to_csv(self.file_path, index=False)

    def add_record(self, record):
        record_data = {key: record.get(key, "") for key in self.COLUMNS}
        df = pd.DataFrame([record_data])
        if os.path.exists(self.file_path) and os.path.getsize(self.file_path) > 0:
            df.to_csv(self.file_path, mode="a", header=False, index=False)
        else:
            df.to_csv(self.file_path, index=False)

    def get_records(self):
        if not os.path.exists(self.file_path):
            return pd.DataFrame(columns=self.COLUMNS)
        return pd.read_csv(self.file_path)

    def download_records(self):
        df = self.get_records()
        buffer = StringIO()
        df.to_csv(buffer, index=False)
        return buffer.getvalue().encode("utf-8")
