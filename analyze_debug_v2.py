
import json
from bs4 import BeautifulSoup

def find_paths(obj, key_target, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            current_path = f"{path}.{k}" if path else k
            if k == key_target:
                print(f"FOUND '{key_target}' at: {current_path}")
                if isinstance(v, list):
                    print(f"  Type: List, Length: {len(v)}")
                else:
                    print(f"  Type: {type(v)}, Value: {str(v)[:100]}")
            
            if isinstance(v, (dict, list)):
                find_paths(v, key_target, current_path)
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            current_path = f"{path}[{i}]"
            find_paths(item, key_target, current_path)

try:
    with open("debug_tiktok.html", "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    script = soup.find("script", id="__UNIVERSAL_DATA_FOR_REHYDRATION__")
    
    if script:
        try:
            data = json.loads(script.string)
            print("Successfully parsed JSON.")
            print("Searching for 'comments'...")
            find_paths(data, "comments")
            print("\nSearching for 'commentCount'...")
            find_paths(data, "commentCount")
            print("\nSearching for 'itemStruct'...")
            find_paths(data, "itemStruct")
        except json.JSONDecodeError:
            print("Failed to decode JSON.")
    else:
        print("Script tag not found.")

except Exception as e:
    print(f"An error occurred: {e}")
