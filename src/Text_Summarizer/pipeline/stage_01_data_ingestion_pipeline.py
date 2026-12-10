from src.Text_Summarizer.config.configuration import ConfigurationManager
from src.Text_Summarizer.entity import DataIngestionConfig
from src.Text_Summarizer.components.data_ingestion import DataIngestion
from src.Text_Summarizer.logging import logger


class DataIngestionPipeline:
    def __init__(self):
        pass
    def initiate_data_ingestion(self):
        logger.info("Initiating data ingestion pipeline...")
        config=ConfigurationManager()
        data_ingestion_config=config.get_data_ingestion_config()
        data_ingestion=DataIngestion(config=data_ingestion_config)
        data_ingestion.download_data()
        data_ingestion.extract_zip_file()
        logger.info("Data ingestion pipeline completed successfully.")


