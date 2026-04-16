import logging
import os

def get_logger():
    os.makedirs("reports", exist_ok=True)

    logging.basicConfig(
        filename="reports/api.log",
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )
    return logging.getLogger()


