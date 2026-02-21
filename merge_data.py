import json
import os

def merge_data(keyword, youtube_file, tiktok_file, output_file):
    final_data = {
        "keyword": keyword,
        "total_videos": 0,
        "platforms": {
            "tiktok": [],
            "youtube": []
        }
    }

    # Load YouTube Data
    if os.path.exists(youtube_file):
        try:
            with open(youtube_file, 'r', encoding='utf-8') as f:
                yt_data = json.load(f)
                final_data["platforms"]["youtube"] = yt_data
        except Exception as e:
            print(f"Error loading YouTube data: {e}")
    else:
        print(f"Warning: {youtube_file} not found.")

    # Load TikTok Data
    if os.path.exists(tiktok_file):
        try:
            with open(tiktok_file, 'r', encoding='utf-8') as f:
                tt_data = json.load(f)
                final_data["platforms"]["tiktok"] = tt_data
        except Exception as e:
            print(f"Error loading TikTok data: {e}")
    else:
        print(f"Warning: {tiktok_file} not found.")

    # Calculate total
    final_data["total_videos"] = len(final_data["platforms"]["youtube"]) + len(final_data["platforms"]["tiktok"])

    # Save
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(final_data, f, ensure_ascii=False, indent=2)
    
    print(f"Merged data saved to {output_file}")
    print(f"Total YouTube videos: {len(final_data['platforms']['youtube'])}")
    print(f"Total TikTok videos: {len(final_data['platforms']['tiktok'])}")

if __name__ == "__main__":
    merge_data(
        "fresh graduate pencari kerja",
        "youtube_data.json",
        "tiktok_data.json",
        "result.json"
    )
