#!/usr/bin/env python3
"""
YouTube Transcript Extractor with Timestamps
"""

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound, VideoUnavailable
import re
import sys

def extract_video_id(url_or_id: str) -> str:
    """Extract YouTube video ID from URL or ID"""
    if re.fullmatch(r"[A-Za-z0-9_\-]{11,}", url_or_id):
        return url_or_id
    patterns = [
        r"(?:v=|\/v\/|youtu\.be\/|\/embed\/)([A-Za-z0-9_\-]{11,})",
        r"youtube\.com\/shorts\/([A-Za-z0-9_\-]{11,})"
    ]
    for p in patterns:
        m = re.search(p, url_or_id)
        if m:
            return m.group(1)
    m = re.search(r"([A-Za-z0-9_\-]{11,})", url_or_id)
    if m:
        return m.group(1)
    raise ValueError("❌ Video ID not found in URL.")

def seconds_to_hms(seconds: float) -> str:
    """Convert seconds to HH:MM:SS"""
    seconds = int(seconds)
    h = seconds // 3600
    m = (seconds % 3600) // 60
    s = seconds % 60
    if h > 0:
        return f"{h:02}:{m:02}:{s:02}"
    else:
        return f"{m:02}:{s:02}"

def main():
    url = input("🔗 Enter YouTube Video URL: ").strip()

    try:
        video_id = extract_video_id(url)
    except ValueError as e:
        print(e)
        sys.exit(1)

    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=['ur', 'en'])
    except NoTranscriptFound:
        print("❌ Transcript not found for this video.")
        sys.exit(1)
    except TranscriptsDisabled:
        print("❌ Transcripts are disabled for this video.")
        sys.exit(1)
    except VideoUnavailable:
        print("❌ Video is unavailable.")
        sys.exit(1)
    except Exception as e:
        print("❌ Error:", e)
        sys.exit(1)

    print("\n================= Transcript =================\n")
    for entry in transcript:
        start_time = seconds_to_hms(entry['start'])
        text = entry['text'].replace("\n", " ")
        print(f"[{start_time}] {text}")

    print("\n==============================================\n")
    print("✅ Transcript extracted successfully. Copy from above.")

if __name__ == "__main__":
    main()
