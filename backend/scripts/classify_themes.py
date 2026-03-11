# classify_themes.py
import json
import os
from groq import Groq

client = Groq(api_key="TA_CLE_GROQ_ICI")

# Thèmes possibles — adapte selon la chaîne
THEMES = [
    "Finance & Investissement",
    "Entrepreneuriat",
    "Développement personnel",
    "Immobilier",
    "Crypto & Web3",
    "Mindset & Motivation",
    "Autre"
]

def classify(title, transcript_preview):
    prompt = f"""Tu es un assistant qui classe des vidéos YouTube par thème.

Titre de la vidéo : {title}
Début du transcript : {transcript_preview[:500]}

Thèmes disponibles : {', '.join(THEMES)}

Réponds UNIQUEMENT avec le nom exact du thème le plus approprié, rien d'autre."""

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=20
    )
    return response.choices[0].message.content.strip()

def main():
    with open("all_transcripts.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    for i, video in enumerate(data):
        print(f"[{i+1}/{len(data)}] Classification : {video['title']}")
        theme = classify(video["title"], video["transcript"])
        
        # Vérifie que le thème est valide
        if theme not in THEMES:
            theme = "Autre"
        
        video["theme"] = theme
        print(f"  → {theme}")

    with open("all_transcripts_classified.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("\n✅ Classification terminée !")

if __name__ == "__main__":
    main()
