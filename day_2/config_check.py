import os
from dotenv import load_dotenv
import logging

logging.basicConfig(level= logging.INFO)


load_dotenv()

api_key = os.getenv("API_KEY")

if api_key:
    logging.info("Api Key Loaded")
else:
    logging.error("Api Key Missing")

