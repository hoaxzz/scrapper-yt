
from bs4 import BeautifulSoup
from collections import Counter

try:
    with open("debug_tiktok.html", "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    classes = []
    
    for element in soup.find_all(class_=True):
        classes.extend(element["class"])
        
    count = Counter(classes)
    
    print("Top 50 most common classes:")
    for cls, freq in count.most_common(50):
        print(f"{cls}: {freq}")

    print("\nClasses containing 'comment':")
    for cls in count:
        if "comment" in cls.lower():
            print(cls)
            
    print("\nClasses containing 'user':")
    for cls in count:
        if "user" in cls.lower():
            print(cls)

except Exception as e:
    print(f"Error: {e}")
