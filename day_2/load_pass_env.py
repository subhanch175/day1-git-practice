import os
import logging
from dotenv import load_dotenv


logging.basicConfig(level= logging.INFO)

load_dotenv()

def get_base_url():
    
    base_url = os.getenv("BASE_URL")
    if not base_url:
        logging.error("Base Url Missing")
        return None
    logging.info("Base Url Load")
    return base_url

get_base_url()