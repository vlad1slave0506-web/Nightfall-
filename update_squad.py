import json, datetime, urllib.request, urllib.parse
CLUB = "Nightfall NFC"
PLATFORM = "common-gen5"  # PS5, Xbox Series X|S, PC
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36",
    "Accept": "application/json",
    "Accept-Language": "en-US,en;q=0.9",
    "Origin": "https://www.ea.com",
    "Referer": "https://www.ea.com/",
}

def get(path, **q):
    q["platform"] = PLATFORM
    url = f"https://proclubs.ea.com/api/fc/{path}?{urllib.parse.urlencode(q)}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=30) as r:
        return json.load(r)

found = get("allTimeLeaderboard/search", clubName=CLUB)
club = next((c for c in found if c["clubInfo"]["name"].lower() == CLUB.lower()), None)
if not club:
    raise SystemExit("Клуб не знайдено. Перевірте назву та платформу.")
members = get("members/stats", clubId=club["clubId"])["members"]
data = {"updated": datetime.datetime.now(datetime.timezone.utc).isoformat(), "members": members}
with open("squad.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)
print("Гравців:", len(members))
