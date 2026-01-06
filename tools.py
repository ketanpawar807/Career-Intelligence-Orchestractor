import requests
from config import SERPER_API_KEY

def search_company(company_name):
    if not SERPER_API_KEY:
        return "No web search API key provided."

    url = "https://google.serper.dev/search"
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }
    payload = {
        "q": company_name
    }

    response = requests.post(url, headers=headers, json=payload)
    data = response.json()

    snippets = []
    for item in data.get("organic", [])[:3]:
        snippets.append(item.get("snippet", ""))

    return " ".join(snippets)
