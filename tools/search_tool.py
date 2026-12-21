import os
from dotenv import load_dotenv
from tavily import TavilyClient

# Ana klasördeki .env dosyasını oku
load_dotenv()

# API anahtarını al
api_key = os.getenv("TAVILY_API_KEY")

# Tavily istemcisini oluştur
client = TavilyClient(api_key=api_key)


def search_web(query):

    response = client.search(
        query,
        max_results=5
    )

    results = []

    for item in response["results"]:

        results.append({
            "title": item["title"],
            "url": item["url"],
            "content": item["content"]
        })

    return results

if __name__ == "__main__":

    results = search_web("Apple competitors")

    for result in results:
        print("----------------------")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Content:", result["content"][:200])
