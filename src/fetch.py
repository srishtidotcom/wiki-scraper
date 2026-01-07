import requests
from urllib.parse import quote

def fetch_summary(term):
    term = quote(term)  # URL encode
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{term}"

    headers = {
        "User-Agent": "WikipediaScraper/1.0 (https://example.com)"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return None

    data = response.json()
    return data.get("extract")
