
from bs4 import BeautifulSoup
from collections import Counter

try:
    with open("debug_page_source.html", "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    data_e2e = []
    
    for element in soup.find_all(attrs={"data-e2e": True}):
        data_e2e.append(element["data-e2e"])
        
    count = Counter(data_e2e)
    
    print("Top 50 most common data-e2e attributes:")
    for attr, freq in count.most_common(50):
        print(f"{attr}: {freq}")
        
    print("\nAttributes containing 'comment':")
    for attr in count:
        if "comment" in attr.lower():
            print(attr)

except Exception as e:
    print(f"Error: {e}")
