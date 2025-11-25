from bs4 import BeautifulSoup
import requests

def get_url_text(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        html_content = response.text
        soup = BeautifulSoup(html_content, 'html.parser')
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
            
        # Extract text
        text = soup.get_text(separator='\n', strip=True)
        
        # Basic text cleaning
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        content = '\n'.join(lines)

        # Truncate if too long (e.g., for API limits)
        max_length = 4000
        if len(content) > max_length:
            content = content[:max_length] + "..."
        
        return content
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")


if __name__ == "__main__":
    get_url_text("https://docs.langchain.com/oss/python/integrations/document_loaders/web_base")