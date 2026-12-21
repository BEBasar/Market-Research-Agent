import os
from dotenv import load_dotenv
from tavily import TavilyClient

# .env dosyasını oku
load_dotenv()

# API anahtarını al
api_key = os.getenv("TAVILY_API_KEY")

# Tavily bağlantısını oluştur
client = TavilyClient(api_key=api_key)

# İnternette arama yap
response = client.search("Apple company products and competitors")

# Sonuçları ekrana yazdır
for result in response["results"]:
    print("----------------------")
    print("Title:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"][:300])
