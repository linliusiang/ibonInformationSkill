import requests
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))
api_key = os.environ.get("IBON_API_KEY")
host = os.environ.get("IBON_API_HOST", "127.0.0.1")

url = f"http://{host}:9846/api/v1/store_data_GD"
headers = {"X-API-Key": api_key}
params = {"Store_status": 0, "limit": 1000, "skip": 0}

total_count = 0
while True:
    res = requests.get(url, headers=headers, params=params)
    if res.status_code != 200:
        print(f"Error {res.status_code}: {res.text}")
        break
    
    data_json = res.json()
    items = data_json.get("data", [])
    
    if not items:
        break
        
    total_count += len(items)
    print(f"Fetched {total_count} stores so far...")
    
    if len(items) < 1000:
        break
        
    params["skip"] += 1000
    
print(f"Total open stores (Store_status=0): {total_count}")
