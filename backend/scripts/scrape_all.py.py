# scrape_all.py
import warnings
warnings.filterwarnings("ignore")

import json
import os
import re
import subprocess
from youtube_transcript_api import YouTubeTranscriptApi

# ─── CONFIG ───────────────────────────────────────────
CHANNEL_URL = "https://www.youtube.com/@OusmaneTimera"
OUTPUT_DIR  = "transcripts"
os.makedirs(OUTPUT_DIR, exist_ok=True)
# ──────────────────────────────────────────────────────

def get_video_list(channel_url):
    """Récupère toutes les vidéos via yt-dlp"""
    print("📥 Récupération de la liste des vidéos...")
    result = subprocess.run([
        "yt-dlp",
        "--flat-playlist",
        "--print", "%(id)s|%(title)s",
        channel_url
    ], capture_output=True, text=True)
    
    videos = []
    for line in result.stdout.strip().split("\n"):
        if "|" in line:
            vid_id, title = line.split("|", 1)
            videos.append({"id": vid_id, "title": title})
    
    print(f"✅ {len(videos)} vidéos trouvées")
    return videos

def get_transcript(video_id):
    ytt = YouTubeTranscriptApi()
    try:
        segments = ytt.fetch(video_id, languages=['fr', 'en'])
        return " ".join(s.text for s in segments)
    except Exception:
        try:
            tlist = ytt.list(video_id)
            t = next(iter(tlist))
            segments = t.fetch()
            return " ".join(s.text for s in segments)
        except Exception as e:
            print(f"  ❌ Pas de transcript : {e}")
            return None

def main():
    videos = get_video_list(CHANNEL_URL)
    all_data = []

    for i, video in enumerate(videos):
        vid_id = video["id"]
        title  = video["title"]
        print(f"\n[{i+1}/{len(videos)}] {title}")

        text = get_transcript(vid_id)
        if not text:
            continue

        data = {
            "id":       vid_id,
            "title":    title,
            "url":      f"https://youtube.com/watch?v={vid_id}",
            "transcript": text,
            "theme":    None   # sera rempli à l'étape 2
        }
        all_data.append(data)

        # Sauvegarde individuelle
        safe = re.sub(r'[^\w\s-]', '', title)[:50]
        with open(f"{OUTPUT_DIR}/{vid_id}_{safe}.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"  ✅ Transcript sauvegardé")

    # Fichier global
    with open("all_transcripts.json", "w", encoding="utf-8") as f:
        json.dump(all_data, f, ensure_ascii=False, indent=2)

    print(f"\n🎉 {len(all_data)} transcripts dans all_transcripts.json")

if __name__ == "__main__":
    main()
