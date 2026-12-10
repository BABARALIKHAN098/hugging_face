import os
import zipfile
from pathlib import Path
from urllib import request

from src.Text_Summarizer.logging import logger
from src.Text_Summarizer.entity import DataIngestionConfig


class DataIngestion:
    def __init__(self, config: DataIngestionConfig):
        self.config = config

    def download_data(self):
        """Download the dataset if it does not already exist."""

        local_data_file = self.config.local_data_file

        if not os.path.exists(local_data_file):
            os.makedirs(
                os.path.dirname(local_data_file),
                exist_ok=True
            )

            filename, headers = request.urlretrieve(
                self.config.source_URL,
                local_data_file
            )

            logger.info(f"Data downloaded successfully: {filename}")

        else:
            logger.info(
                f"Data already exists at: {local_data_file}"
            )

    def extract_zip_file(self):
        """Extract the downloaded ZIP dataset."""

        unzip_path = self.config.unzip_dir

        os.makedirs(unzip_path, exist_ok=True)

        with zipfile.ZipFile(
            self.config.local_data_file,
            "r"
        ) as zip_ref:

            zip_ref.extractall(unzip_path)

        logger.info(
            f"Dataset extracted successfully into: {unzip_path}"
        )
