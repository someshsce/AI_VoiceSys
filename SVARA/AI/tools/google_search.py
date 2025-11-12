import os
import requests
from bs4 import BeautifulSoup
from langchain_core.tools import Tool
from langchain_google_community import GoogleSearchAPIWrapper

os.environ["GOOGLE_CSE_ID"] = "d7a6f584f242340ef"
os.environ["GOOGLE_API_KEY"] = "AIzaSyCFuoFQwvZVFLFQv7qWhVbDi1C7QJ8QQJU"

searchAPI = GoogleSearchAPIWrapper()

def get_full_content(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        paragraphs = soup.find_all('p')
        content = " ".join(p.get_text() for p in paragraphs[:11])
        return content
    except requests.RequestException as e:
        print(f"Failed to retrieve content from {url}: {e}")
        return "Content not available"

def top5_results(query):
    results = searchAPI.results(query, num_results=5)
    answer = ""
    for result in results:
        full_content = get_full_content(result['link'])
        result['full_content'] = full_content
        answer += (f"Title: {result['title']}\nLink: {result['link']}\nSnippet: {result['snippet']}\nFull Content: {result['full_content']}\n\n")
    
    return answer

search = Tool(
    name="Google Search Snippets, Titles, and Links",
    description="Search Google for recent results.",
    func=top5_results,
)

# if __name__ == "__main__":
#     query = "Tell me about Sri Sri University."
#     print(top5_results(query))