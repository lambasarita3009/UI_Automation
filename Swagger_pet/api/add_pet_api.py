import requests
from requests import HTTPError

from utils.config import header, Base_url
from utils.readers import read_excel_file

def add_pet():
    # Base_url = get_base_url()
    url = f"{Base_url}/pet"
    sheet_name = "Sheet1"
    testdata = read_excel_file(sheet_name)
    test_data = dict(testdata)
    
    payload = {
        "id": test_data.get("id"),
        "name": test_data.get("name"),
        "status": test_data.get("status"),
    }
    
    try:
        response = requests.post(url, headers=header, json=payload)
        print(response.json())
        return response.json()
    except HTTPError as e:
        raise HTTPError(f"Error adding pet: {e} ")
    
