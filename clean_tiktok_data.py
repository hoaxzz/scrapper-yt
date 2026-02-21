
import json
import re
import os

def clean_text(text):
    if not text: return ""
    # Strip TikTok metadata from end of comment
    # 1w ago, 3d ago, 1h ago, 5m ago, 10s ago
    text = re.sub(r'\s*\.?\s*\d+[dhmsw]\s+ago.*', '', text, flags=re.IGNORECASE)
    # 1-23 Reply 5
    text = re.sub(r'\s*\d+-\d+\s+Reply.*', '', text, flags=re.IGNORECASE)
    # Generic Reply X
    text = re.sub(r'\s+Reply\s+\d+.*', '', text, flags=re.IGNORECASE)
    return text.strip()

def clean_file(filename):
    if not os.path.exists(filename): return
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    for entry in data:
        comments = entry.get("comments", [])
        cleaned_comments = {} # cleaned_text -> (author, raw_text)
        
        for c in comments:
            author = c.get("author", "Unknown")
            raw_text = c.get("text", "")
            text = clean_text(raw_text)
            
            if not text: continue
            
            # Heuristic: if we have the same text, prefer the one with a non-Unknown author
            if text in cleaned_comments:
                existing_author, _ = cleaned_comments[text]
                if existing_author == "Unknown" and author != "Unknown":
                    cleaned_comments[text] = (author, text)
            else:
                cleaned_comments[text] = (author, text)
        
        # Final pass: remove remaining "Unknown" if a mostly-similar text exists with an author
        # (Optional, but let's stick to exact matches for now to be safe)
        
        entry["comments"] = [{"author": a, "text": t} for a, t in cleaned_comments.values()]
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Cleaned {filename}")

if __name__ == "__main__":
    clean_file("tiktok_data.json")
