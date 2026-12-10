import logging
import os
import sys

Log_dir="logs"
logging_str="[%(asctime)s: %(levelname)s: %(module)s]: %(message)s"
log_file_path=os.path.join(Log_dir,"logfile.log")
os.makedirs(Log_dir,exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format=logging_str,
    handlers=[
        logging.FileHandler(log_file_path),
        logging.StreamHandler(sys.stdout)

    ]
)

logger=logging.getLogger("Summarizer_logger")
