
from bs4 import BeautifulSoup

try:
    with open("debug_page_source.html", "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    
    print(f"Page Title: {soup.title.string if soup.title else 'No Title'}")
    
    # Check for login modal
    login_text = soup.find(string=lambda text: text and "Log in" in text)
    if login_text:
        print(f"Found 'Log in' text: {login_text.strip()[:100]}")
        
    # Check for Captcha
    captcha = soup.find(string=lambda text: text and ("Captcha" in text or "Verify" in text))
    if captcha:
        print(f"Found Captcha text: {captcha.strip()[:100]}")
        
    # Check for generic error
    error = soup.find(string=lambda text: text and "Something went wrong" in text)
    if error:
        print(f"Found Error text: {error.strip()[:100]}")

    # Check for video player
    video = soup.find("video")
    if video:
        print("Found <video> tag.")
    else:
        print("No <video> tag found.")

except Exception as e:
    print(f"Error: {e}")
