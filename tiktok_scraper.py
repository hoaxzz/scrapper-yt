
import json
import time
import sys
import os
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By

def get_tiktok_urls(keyword, max_videos=20):
    if os.path.exists("tiktok_urls.json"):
        try:
            with open("tiktok_urls.json", "r") as f:
                urls = json.load(f)
                return urls[:max_videos]
        except: pass
    return []

def scrape_tiktok_details_selenium(video_urls):
    print(f"Extracting details and comments for {len(video_urls)} videos using Selenium...", flush=True)
    results = []
    
    if os.path.exists("tiktok_data.json"):
        try:
            with open("tiktok_data.json", "r", encoding="utf-8") as f:
                results = json.load(f)
                processed_urls = {r['video_url'] for r in results}
                video_urls = [u for u in video_urls if u not in processed_urls]
                print(f"Resuming: {len(results)} already scraped. {len(video_urls)} remaining.", flush=True)
        except: pass

    options = uc.ChromeOptions()
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--no-first-run')
    options.add_argument("--mute-audio")
    
    driver = uc.Chrome(options=options)
    
    try:
        for i, url in enumerate(video_urls):
            try:
                print(f"Processing: {url}", flush=True)
                driver.get(url)
                time.sleep(10) 
                
                # 1. Close Modals
                try:
                    close_btn = driver.find_element(By.CSS_SELECTOR, '[data-e2e="modal-close-inner-button"]')
                    close_btn.click()
                    print("  Closed login modal.", flush=True)
                    time.sleep(1)
                except: pass

                # 2. Click Comment Count to open side panel
                try:
                    selectors = [
                        '[data-e2e="comment-count"]',
                        '[data-e2e="comment-icon"]',
                        'button[class*="ButtonActionItem"]',
                        'span[data-e2e="comment-count"]',
                        'div[class*="DivActionItemContainer"]',
                        '[aria-label*="comment"]',
                        '[aria-label*="댓글"]',
                        '[aria-label*="komentar"]'
                    ]
                    clicked = False
                    
                    # Try selectors first
                    for sel in selectors:
                        try:
                            buttons = driver.find_elements(By.CSS_SELECTOR, sel)
                            for btn in buttons:
                                if btn.is_displayed():
                                    driver.execute_script("arguments[0].click();", btn)
                                    print(f"  Clicked comment button using selector: {sel}", flush=True)
                                    clicked = True
                                    break
                            if clicked: break
                        except: pass
                    
                    # Try Click by Text fallback
                    if not clicked:
                        try:
                            all_btns = driver.find_elements(By.TAG_NAME, "button")
                            for b in all_btns:
                                txt = b.text.lower()
                                if any(w in txt for w in ["comment", "komentar", "replies"]):
                                    driver.execute_script("arguments[0].click();", b)
                                    print(f"  Clicked comment button via text content: '{txt}'", flush=True)
                                    clicked = True
                                    break
                        except: pass
                    
                    if not clicked:
                        print("  Could not click comment button, trying to find container directly...", flush=True)
                    
                    time.sleep(5)
                except Exception as e:
                    print(f"  Error in comment button logic: {e}", flush=True)

                # 3. Comprehensive Extraction Logic
                comments_data = {} # author+text hash -> comment object
                last_height = 0
                scroll_attempts = 0
                max_scroll_idle = 40 # Increased idle threshold
                
                print("  Starting comprehensive extraction...", flush=True)
                
                # Identify comment list container
                container = None
                container_selectors = [
                    'div[class*="DivCommentListContainer"]',
                    '[data-e2e="comment-list"]',
                    'div[class*="CommentListContainer"]',
                    'div[class*="CommentList"]',
                    'section[class*="SectionComment"]'
                ]
                
                for sel in container_selectors:
                    try:
                        container = driver.find_element(By.CSS_SELECTOR, sel)
                        if container and container.is_displayed(): 
                            print(f"  Found container using: {sel}", flush=True)
                            break
                    except: pass

                if not container:
                    # Heuristic: Find the most scrollable element that likely contains comments
                    try:
                        potential_containers = driver.find_elements(By.CSS_SELECTOR, 'div[style*="overflow-y: scroll"], div[style*="overflow-y: auto"], div[class*="Scroll"]')
                        for pc in potential_containers:
                            if "comment" in pc.get_attribute("class").lower() or "comment" in pc.text.lower()[:500]:
                                container = pc
                                print("  Found potential container via scroll style heuristic.", flush=True)
                                break
                    except: pass

                if not container:
                    print("  Warning: Could not find specialist comment container. Using body scroll.", flush=True)

                while scroll_attempts < max_scroll_idle:
                    # A. Expand replies
                    try:
                        reply_selectors = [
                            '[data-e2e="view-more-1"]',
                            '[data-e2e="view-more-2"]',
                            'p[class*="PReplyActionText"]',
                            'div[class*="DivReplyActionContainer"]'
                        ]
                        for sel in reply_selectors:
                            reply_buttons = driver.find_elements(By.CSS_SELECTOR, sel)
                            for btn in reply_buttons:
                                try:
                                    text = btn.text.lower()
                                    if "view" in text or "replies" in text or "more" in text or "lihat" in text:
                                        driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});", btn)
                                        time.sleep(0.5)
                                        driver.execute_script("arguments[0].click();", btn)
                                        time.sleep(1.2)
                                except: pass
                    except: pass

                    # B. Extract visible comments
                    comment_selectors = [
                        '[data-e2e="comment-level-1"]',
                        '[data-e2e="comment-level-2"]',
                        'div[class*="DivCommentItemContainer"]',
                        'div[class*="CommentItem"]'
                    ]
                    
                    found_at_this_step = 0
                    for sel in comment_selectors:
                        elements = driver.find_elements(By.CSS_SELECTOR, sel)
                        for el in elements:
                            try:
                                # Extract text
                                text = ""
                                text_selectors = ['[data-e2e$="content"]', '[data-e2e="comment-text"]', 'p[class*="PCommentText"]', 'p[class*="CommentText"]']
                                for t_sel in text_selectors:
                                    try: 
                                        text = el.find_element(By.CSS_SELECTOR, t_sel).text
                                        if text: break
                                    except: pass
                                
                                if not text:
                                    # Fallback: parse whole text, usually first line is author
                                    full_text = el.text
                                    lines = [l for l in full_text.split('\n') if l.strip()]
                                    if len(lines) >= 2:
                                        author = lines[0]
                                        text = " ".join(lines[1:])
                                    else:
                                        author = "Unknown"
                                        text = full_text

                                # Extract author if not already found
                                if 'author' not in locals() or author == "Unknown":
                                    author = "Unknown"
                                    author_selectors = ['[data-e2e$="author-name"]', '[data-e2e^="comment-username"]', 'span[class*="SpanUserNameText"]', 'a[class*="StyledUserLinkName"]']
                                    for a_sel in author_selectors:
                                        try:
                                            author = el.find_element(By.CSS_SELECTOR, a_sel).text
                                            if author: break
                                        except: pass

                                if text and text != "No text":
                                    # Heuristic ID: author + first 50 chars of text
                                    cid = f"{author}_{text[:50]}"
                                    if cid not in comments_data:
                                        comments_data[cid] = {"author": author, "text": text}
                                        found_at_this_step += 1
                            except: pass
                        if found_at_this_step > 0: break # If we found comments with one selector suite, move on

                    if found_at_this_step > 0:
                        scroll_attempts = 0
                        print(f"    Found {found_at_this_step} new comments (Total: {len(comments_data)})", flush=True)
                    else:
                        scroll_attempts += 1
                        if scroll_attempts % 5 == 0:
                            print(f"    No new comments for {scroll_attempts} scrolls...", flush=True)
                    
                    # C. Scroll behavior
                    if container:
                        driver.execute_script("arguments[0].scrollTop += 1200;", container)
                    else:
                        driver.execute_script("window.scrollBy(0, 1000);")
                    
                    time.sleep(2)
                    
                    # D. End detection
                    try:
                        new_height = driver.execute_script("return arguments[0].scrollHeight", container) if container else driver.execute_script("return document.body.scrollHeight")
                        if new_height == last_height and found_at_this_step == 0:
                            # Try one last aggressive scroll
                            if scroll_attempts > 15: break
                        last_height = new_height
                    except: break

                # Final assembly
                comments = list(comments_data.values())
                
                # Metadata
                def safe_get_text(sel):
                    try: return driver.find_element(By.CSS_SELECTOR, sel).text
                    except: return ""

                metadata = {
                    "title": driver.title,
                    "description": safe_get_text('[data-e2e="video-desc"]'),
                    "like_count": safe_get_text('[data-e2e="like-count"]'),
                    "comment_count": safe_get_text('[data-e2e="comment-count"]')
                }

                results.append({
                    "video_url": url,
                    "metadata": metadata,
                    "comments": comments
                })
                
                with open("tiktok_data.json", "w", encoding="utf-8") as f:
                    json.dump(results, f, ensure_ascii=False, indent=2)
                print(f"  Successfully saved {len(comments)} comments.", flush=True)

            except Exception as e:
                print(f"Error processing {url}: {e}", flush=True)
                
    finally:
        driver.quit()
    return results

if __name__ == "__main__":
    # Limit to 5 videos for testing as requested
    urls = get_tiktok_urls("fresh graduate pencari kerja", 5)
    if urls:
        scrape_tiktok_details_selenium(urls)
