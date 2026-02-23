import yt_dlp
import json
import os
import time
import random

# --- CONFIGURATION & FILTERS ---
IRRELEVANT_KEYWORDS = [
    # Basic music
    "album lengkap", "audio official", "audio only", "best songs",
    "complete songs", "discography", "dj remix", "full album",
    "full song", "full songs", "instrumental", "karaoke",
    "kumpulan lagu", "lagu lengkap", "lagu terbaru", "lagu",
    "live music", "lirik lagu", "lyric video", "lyric", "lyrics",
    "music compilation", "music video", "music", "mv",
    "official audio", "official lyric", "official music video",
    "official video", "ost", "playlist lagu", "remix",
    "song", "soundtrack", "top hits", "video lirik",
    "visualizer", "[mv]", "[official video]",

    # Tambahan internasional
    "official mv", "official clip", "clip officiel",
    "audio version", "video official", "official soundtrack",
    "radio edit", "extended version", "slowed", "reverb",
    "slowed reverb", "sped up", "nightcore",
    "8d audio", "bass boosted", "cover song",
    "guitar cover", "piano cover", "drum cover",
    "acoustic cover", "cover version",

    # DJ / EDM / TikTok
    "dj viral", "dj terbaru", "dj full bass",
    "dj tiktok", "tiktok version", "sound tiktok",
    "soundtrack film", "soundtrack sinetron",

    # Performance & live
    "live concert", "live performance",
    "konser", "konsert", "live session",
    "stage performance",

    # Compilation & playlist
    "nonstop", "mix terbaru", "music mix",
    "best of", "the best of", "greatest hits",
    "full track", "full playlist",

    # Artis indicators
    "feat.", "ft.", "featuring",
    "prod.", "produced by",

    # Shorts music
    "#shortsmusic", "short music", "JKT48"
]

def is_relevant_video(info):
    """Checks if a video is relevant (not music/song related)."""
    title = (info.get('title') or "").lower()
    channel = (info.get('uploader') or "").lower()
    description = (info.get('description') or "").lower()
    categories = [c.lower() for c in info.get('categories', [])]
    
    # 1. Filter by category
    if "music" in categories:
        return False, "Music Category"
        
    # 2. Filter by keywords in title, channel, or description
    for kw in IRRELEVANT_KEYWORDS:
        kw_lower = kw.lower()
        if kw_lower in title:
            return False, f"Keyword in Title: {kw}"
        if kw_lower in channel:
            return False, f"Keyword in Channel: {kw}"
        if kw_lower in description:
            return False, f"Keyword in Description: {kw}"
    
    return True, None

import random

def scrape_youtube(keyword, max_videos=100):
    """Scraper with pre-filtering and auto-skip capabilities."""
    ydl_opts = {
        'quiet': True,
        'extract_flat': True,
        'ignoreerrors': True,
        'no_warnings': True,
        # Mengembalikan fitur komentar sesuai permintaan user
        'getcomments': True, 
        'extract_comments': True,
    }

    print(f"Searching for '{keyword}' on YouTube...")
    
    potential_urls = []
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            search_results = ydl.extract_info(f"ytsearch{max_videos}:{keyword}", download=False)
            if 'entries' in search_results:
                for entry in search_results['entries']:
                    if not entry or not entry.get('url'):
                        continue
                    
                    # --- AUTO-SKIP IRRELEVANT (PRE-FILTER) ---
                    title = (entry.get('title') or "").lower()
                    channel = (entry.get('uploader') or "").lower()
                    
                    is_irrelevant = False
                    for kw in IRRELEVANT_KEYWORDS:
                        kw_lower = kw.lower()
                        if kw_lower in title or kw_lower in channel:
                            is_irrelevant = True
                            break
                    
                    if is_irrelevant:
                        continue
                        
                    potential_urls.append(entry['url'])
        except Exception as e:
            print(f"Error during search: {e}")

    print(f"Found {len(potential_urls)} potentials after pre-filtering. Extracting details...")

    results = []
    ydl_opts['extract_flat'] = False 
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for url in potential_urls:
            try:
                # Randomized sleep to avoid block
                time.sleep(1 + random.random() * 2)
                
                print(f"Processing: {url}")
                info = ydl.extract_info(url, download=False)
                
                if not info:
                    print(f"   [SKIP] Could not load video info")
                    continue

                relevant, reason = is_relevant_video(info)
                if not relevant:
                    print(f"   [SKIP] {reason}")
                    continue

                # Data Collection
                metadata = {
                    "title": info.get('title'),
                    "description": info.get('description'),
                    "channel": info.get('uploader'),
                    "view_count": info.get('view_count'),
                    "upload_date": info.get('upload_date'),
                    "duration": info.get('duration'),
                    "tags": info.get('tags', []),
                    "categories": info.get('categories')
                }

                # Extract Comments
                comments = []
                raw_comments = info.get('comments', [])
                for c in raw_comments[:50]: # Limit to 50 for speed
                     comments.append({
                         "text": c.get('text'),
                         "author": c.get('author'),
                         "likes": c.get('like_count'),
                         "date": c.get('timestamp')
                     })

                results.append({
                    "video_url": url,
                    "metadata": metadata,
                    "comments": comments
                })
                
            except Exception as e:
                error_msg = str(e).lower()
                if "403" in error_msg or "forbidden" in error_msg:
                    print(f"   [SKIP] Blocked by YouTube (Forbidden)")
                elif "requested format" in error_msg:
                    print(f"   [SKIP] Content signature issue")
                else:
                    print(f"   [SKIP] Error: {e}")
                continue

    return results

if __name__ == "__main__":
    QUERY = "fresh graduate ditolak HR"
    data = scrape_youtube(QUERY, 10000) # Full scrape
    
    output_file = "youtube_fresh_graduate_ditolak_HR.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"\nDone! Scraped {len(data)} relevant videos.")
    print(f"Results saved to {output_file}")