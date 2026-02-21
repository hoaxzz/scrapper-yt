
import json
from bs4 import BeautifulSoup
import re

try:
    with open("debug_tiktok.html", "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    # Try finding the script tag
    script = soup.find("script", id="__UNIVERSAL_DATA_FOR_REHYDRATION__")
    if script:
        data = json.loads(script.string)
        print("Found JSON data!")
        print("Keys:", data.keys())
        
        # Look for comments
        # Usually deeply nested
        # Recursive search for 'comments'
        def find_key(obj, key):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    if k == key:
                        yield v
                    yield from find_key(v, key)
            elif isinstance(obj, list):
                for item in obj:
                    yield from find_key(item, key)

        comments = list(find_key(data, "comments"))
        print(f"Found {len(comments)} 'comments' keys.")
        
        # Check 'ItemModule' or similar
        # print("First 500 chars of JSON:", str(data)[:500])
    else:
        print("Script tag not found via BS4. Trying regex.")
        match = re.search(r'id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', html, re.DOTALL)
        if match:
             data = json.loads(match.group(1))
             print("Found JSON via Regex!")
             print("Keys:", data.keys())
        else:
             print("Not found.")

except Exception as e:
    print(f"Error: {e}")
