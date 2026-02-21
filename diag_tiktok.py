
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time
import json
import sys

# Set stdout to utf-8 just in case
if sys.stdout.encoding.lower() != 'utf-8':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def diagnose(url):
    options = uc.ChromeOptions()
    options.add_argument('--disable-blink-features=AutomationControlled')
    driver = uc.Chrome(options=options)
    
    try:
        print(f"Opening {url}", flush=True)
        driver.get(url)
        time.sleep(15) # Wait even more for lazy loading
        
        # Save page source
        source = driver.page_source
        with open("diag_source.html", "w", encoding="utf-8") as f:
            f.write(source)
        print("Saved diag_source.html", flush=True)
            
        print("Page Title:", driver.title.encode('ascii', 'ignore').decode('ascii'), flush=True)
        
        # Try to find all data-e2e
        elements = driver.find_elements(By.CSS_SELECTOR, "[data-e2e]")
        print(f"Found {len(elements)} elements with data-e2e", flush=True)
        
        e2e_map = {}
        for el in elements:
            try:
                attr = el.get_attribute("data-e2e")
                text = el.text[:100].replace("\n", " ").encode('ascii', 'ignore').decode('ascii')
                e2e_map[attr] = e2e_map.get(attr, []) + [text]
            except: pass
            
        with open("diag_e2e.json", "w", encoding="utf-8") as f:
            json.dump(e2e_map, f, indent=2)
        print("Saved diag_e2e.json", flush=True)
            
        # Try to find all buttons
        buttons = driver.find_elements(By.TAG_NAME, "button")
        btn_info = []
        for b in buttons:
            try:
                if b.text:
                    btn_info.append(b.text.encode('ascii', 'ignore').decode('ascii'))
            except: pass
        print("Buttons on page:", btn_info, flush=True)
        
        # Look for comment section
        try:
            comment_section = driver.find_elements(By.CSS_SELECTOR, '[data-e2e="comment-level-1"]')
            if comment_section:
                print(f"FOUND {len(comment_section)} comment-level-1 elements!", flush=True)
            else:
                print("comment-level-1 exists as a selector but found 0 elements.", flush=True)
        except:
            print("Did NOT find comment-level-1 selector.", flush=True)

    finally:
        try: driver.quit()
        except: pass

if __name__ == "__main__":
    diagnose("https://www.tiktok.com/@bibulbib/video/7483476811372842246")
