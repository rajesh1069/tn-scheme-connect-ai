
import requests
from bs4 import BeautifulSoup

URL = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="

try:
    response = requests.get(URL, timeout=30)

    print("HTTP Status:", response.status_code)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print("Page Title:", soup.title.get_text(strip=True)
          if soup.title else "Not available")

    # Remove unnecessary elements
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator="\n", strip=True)

    # Save extracted content locally
    with open("schemes_raw.txt", "w", encoding="utf-8") as file:
        file.write(text)

    print("\nExtracted content preview:\n")
    print(text[:2000])

    print("\nTotal characters:", len(text))
    print("Saved to schemes_raw.txt")

except requests.RequestException as error:
    print("Website access failed:", error)
