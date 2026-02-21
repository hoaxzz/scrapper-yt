import yt_dlp
import json
import os
from datetime import datetime

def scrape_youtube(keyword, max_videos=10000):
    ydl_opts = {
        'quiet': True,
        'extract_flat': True,  # Don't download videos, just extraction
        'force_generic_extractor': False,
        'ignoreerrors': True,
        'no_warnings': True,
        'simulate': True, # Do not download video
        'dump_single_json': True, 
        'extract_comments': True, # We want comments
        'match_filter': yt_dlp.utils.match_filter_func("!is_live"), # Exclude live streams if possible
    }

    print(f"Searching for '{keyword}' on YouTube...")
    
    # search_query = f"ytsearch{max_videos}:{keyword}"
    
    # Step 1: Get Video URLs
    video_urls = []
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            # We search for more than max_videos because some might be shorts or live
             search_results = ydl.extract_info(f"ytsearch{max_videos*2}:{keyword}", download=False)
             if 'entries' in search_results:
                 for entry in search_results['entries']:
                     if entry and entry.get('url'):
                         video_urls.append(entry['url'])
                         if len(video_urls) >= max_videos:
                             break
        except Exception as e:
            print(f"Error searching: {e}")

    print(f"Found {len(video_urls)} videos. Extracting metadata and comments...")

    results = []
    
    # Step 2: Extract Detail for each video
    # Enable comment extraction
    ydl_opts['extract_flat'] = False 
    ydl_opts['getcomments'] = True
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for url in video_urls:
            try:
                print(f"Processing: {url}")
                info = ydl.extract_info(url, download=False)
                
                # Metadata
                metadata = {
                    "title": info.get('title'),
                    "description": info.get('description'),
                    "channel": info.get('uploader'),
                    "channel_url": info.get('uploader_url'),
                    "view_count": info.get('view_count'),
                    "like_count": info.get('like_count'),
                    "upload_date": info.get('upload_date'),
                    "duration": info.get('duration'),
                    "thumbnail": info.get('thumbnail'),
                    "tags": info.get('tags', []),
                    "comment_count": info.get('comment_count')
                }

                # Comments
                comments = []
                # yt-dlp returns comments in a 'comments' key if available
                # It might be nested. 
                raw_comments = info.get('comments', [])
                if raw_comments:
                    for c in raw_comments:
                         comments.append({
                             "text": c.get('text'),
                             "author": c.get('author'),
                             "likes": c.get('like_count'),
                             "date": c.get('timestamp') # This is usually a timestamp
                         })
                
                results.append({
                    "video_url": url,
                    "metadata": metadata,
                    "comments": comments
                })
                
            except Exception as e:
                print(f"Failed to process {url}: {e}")

    return results

if __name__ == "__main__":
    data = scrape_youtube("fresh graduate pencari kerja", 10000)
    with open("youtube_data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("YouTube scraping complete. Saved to youtube_data.json")
