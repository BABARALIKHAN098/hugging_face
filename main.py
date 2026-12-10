from src.Text_Summarizer.logging import logger
from src.Text_Summarizer.pipeline.stage_01_data_ingestion_pipeline import DataIngestionPipeline
if __name__ == "__main__":
    logger.info("Starting the application...")
    data_ingestion_pipeline = DataIngestionPipeline()
    data_ingestion_pipeline.initiate_data_ingestion()
    logger.info("Application completed successfully.")