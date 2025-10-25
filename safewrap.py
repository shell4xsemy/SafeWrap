import hashlib
import requests
import sys
import os
from dotenv import load_dotenv

# Load .env file for API KEY
load_dotenv()

API_KEY = os.getenv("VT_API_KEY")
if not API_KEY:
    raise ValueError("VT_API_KEY not found")

VT_URL = "https://www.virustotal.com/api/v3/files/"

def find_sha256(file_path):
     hash_obj = hashlib.sha256()
     with open(file_path, "rb") as file:
         while chunk := file.read(8192):
             hash_obj.update(chunk)
     return hash_obj.hexdigest()

def check_vt(file_hash):
    headers = {
        "accept": "application/json", 
        "x-apikey": API_KEY
        }
    response = requests.get(f"{VT_URL}{file_hash}", headers=headers)

    if response.status_code == 200:
        stats = response.json()['data']['attributes']['last_analysis_stats']
        print(f"\nVirusTotal summary for hash {file_hash}:\n")
        for k, v in stats.items():
            print(f" {k}: {v}")
    elif response.status_code == 404:
        print(f"Hash {id} not found on VirusTotal (not previously scanned).")
    else:
        print(f"Error {response.status_code}: {response.text}")

def main():
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} <file_path>")
        sys.exit(1)
    file_path = sys.argv[1]
    file_hash = find_sha256(file_path)
    print(f" Calculated SHA256: {file_hash}")

    check_vt(file_hash)

if __name__ == "__main__":
    main()