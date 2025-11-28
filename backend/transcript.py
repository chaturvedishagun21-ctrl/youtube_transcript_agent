from youtube_transcript_api import YouTubeTranscriptApi
import re


def extract_video_id(url):
    # Remove tracking params like ?si=...
    url = url.split("&")[0]
    url = url.split("?si")[0]

    # Standard watch link
    match = re.search(r"v=([^&]+)", url)
    if match:
        return match.group(1)

    # youtu.be short link
    if "youtu.be" in url:
        return url.split("/")[-1].split("?")[0]

    return None

def get_transcript(url):
    video_id = extract_video_id(url)
    if not video_id:
        return None

    # New API usage — MUST create an instance
    ytt = YouTubeTranscriptApi()

    # fetch() is the new method
    transcript_list = ytt.fetch(video_id)

    full_text = " ".join([item.text for item in transcript_list])
    return full_text

