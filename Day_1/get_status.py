import requests
import logging


logging.basicConfig(level = logging.INFO, format= "%(asctime)s - %(levelname)s - %(message)s")


def get_status(url):
    
    try:
        response = requests.get(url, timeout= 5)
        status = response.status_code
    except requests.exceptions.RequestException as e:
        logging.error(f"Error: {e}")
        return None
    return status


def main():
    
    url = input("Enter Website URL: ")
    logging.info(f"Running With This URL: {url}")
    
    status = get_status(url)
    logging.info(f"Status Code: {status}")

main()