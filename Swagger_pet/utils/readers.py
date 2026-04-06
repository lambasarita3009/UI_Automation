import pandas as pd 
import os 

def read_excel_file(sheet_name):
    
    file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../testdata/testdata.xlsx"))
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"test data not found at : {file_path}")
    
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        return df.to_dict(orient="records")
    except Exception as e:
        raise RunTimeError(f"Error reading test data: {e}")
    