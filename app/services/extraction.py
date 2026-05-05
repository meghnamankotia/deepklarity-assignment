from bs4 import BeautifulSoup
import requests


def extract_text_from_url(url:str):
    try:
        headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Check if the request was successful
        soup = BeautifulSoup(response.text, 'html.parser')
        
        for tag in soup(['script', 'style', 'header', 'footer', 'nav', 'aside']):
            tag.decompose()
        
        return soup.get_text(separator=' ', strip=True)
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return f"Error fetching the URL: {e}"


def extract_recipes_from_url(url: str) -> dict:
    text = extract_text_from_url(url)
    return {"url": url, "title": "Recipe", "content": text}
