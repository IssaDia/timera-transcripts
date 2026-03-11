import sys
from youtube_transcript_api import YouTubeTranscriptApi

# Récupérer le transcript d'une vidéo
video_id = "nArs8cU4IFg"  # L'ID dans l'URL youtube.com/watch?v=XXXX

ytt_api = YouTubeTranscriptApi()
transcript = ytt_api.fetch(video_id, languages=['fr', 'en'])

# Afficher le texte
for segment in transcript:
    print(segment.text) 