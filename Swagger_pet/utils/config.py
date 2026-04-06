import os
from dotenv import load_dotenv

load_dotenv()

Base_url = ("BASE_URL", "https://petstore.swagger.io/v2")
header = {
    "Content-Type": "application/json", 
    "Accept": "application/json"
    }
