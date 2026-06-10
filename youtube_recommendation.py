# Updated emotion to fixed song name lists mapping
emotion_songs = {
    "happy": [
        "andamaa andamaa",
        "golden sparrow",
        "yedi",
        "hey rangulee",
        "neevalle nevvale",
        "parichayam ela"
    ],
    "sad": [
        "badulu thochani",
        "kanu repala kalam thone",
        "em chepanu",
        "em ayipoyave",
        "undipovachu ga ela",
        "selavadigi selavanukoo"
    ],
    "neutral": [
        "pheelings",
        "bujji thalli",
        "godari gattu",
        "poolane",
        "vibe undi baby",
        "monika",
        "koyiaa",
        "viral vayyari",
        "manas aa nuv unde chotu",
        "urugii urugii"
    ],
    "angry": [
        "chogada thara",
        "yeraa yerrani rumulu",
        "kissek",
        "kallajodu kaleji papa",
        "pulser bike",
        "dj tillu",
        "block buster pongal",
        "gunna gunna mamidi",
        "rangamma mangamma",
        "swaamii na swamii"
    ]
}

def recommend_song(emotion):
    # Normalize emotion to lowercase key
    key = emotion.lower()
    # Get song list for the emotion or default empty list
    songs = emotion_songs.get(key, [])
    if songs:
        print(f"Recommended songs for emotion '{emotion}':")
        for s in songs[:4]:  # Limit output to first 3-4 songs
            print("-", s)
        return songs[:4]
    else:
        print(f"No songs found for emotion '{emotion}'.")
        return []
