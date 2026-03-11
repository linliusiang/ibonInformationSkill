import os
import sys
import json
import argparse
import requests
from dotenv import load_dotenv

# Set up paths and load environment variables
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
ENV_PATH = os.path.join(PROJECT_DIR, ".env")

load_dotenv(dotenv_path=ENV_PATH)

API_KEY = os.environ.get("IBON_API_KEY")
ENV_HOST = os.environ.get("IBON_API_HOST", "127.0.0.1")

def query_api(host: str, endpoint: str, skip: int, limit: int, params: dict):
    base_url = f"http://{host}:9846"
    
    if endpoint == "ping":
        url = f"{base_url}/api/v1/ping"
        headers = {}
    elif endpoint in ["store_data_DVersion", "store_data_GD"]:
        if not API_KEY:
            print("Error: IBON_API_KEY not found in environment variables or .env file.")
            print("Please create an .env file from .env.example with the correct X-API-Key.")
            sys.exit(1)
        
        url = f"{base_url}/api/v1/{endpoint}"
        headers = {"X-API-Key": API_KEY}
    else:
        print(f"Error: Unsupported endpoint '{endpoint}'")
        sys.exit(1)

    # Build query params
    query_params = {"skip": skip, "limit": limit}
    if params:
        query_params.update(params)

    try:
        response = requests.get(url, headers=headers, params=query_params)
        
        # If not successful
        if response.status_code != 200:
            print(f"Error: API returned status code {response.status_code}")
            print(response.text)
            sys.exit(1)
            
        data = response.json()
        print(json.dumps(data, ensure_ascii=False, indent=2))
        
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to API: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Query ibon Information API")
    parser.add_argument("--host", type=str, default=ENV_HOST, help="API server IP address")
    parser.add_argument("--endpoint", type=str, required=True, help="API endpoint: ping, store_data_DVersion, store_data_GD")
    parser.add_argument("--skip", type=int, default=0, help="Number of records to skip")
    parser.add_argument("--limit", type=int, default=100, help="Maximum number of records to return")
    parser.add_argument("--params", type=str, default="{}", help="JSON string for additional search parameters")

    args = parser.parse_args()
    
    try:
        additional_params = json.loads(args.params)
    except json.JSONDecodeError:
        print("Error: --params must be a valid JSON string.")
        sys.exit(1)

    query_api(host=args.host, endpoint=args.endpoint, skip=args.skip, limit=args.limit, params=additional_params)
