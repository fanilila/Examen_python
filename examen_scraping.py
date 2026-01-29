import requests
from bs4 import BeautifulSoup

# URL à scraper
url = "https://github.com/GBADAMASS/inggbaabrief3.git"  
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
print("\n--- TITRES ---")
for i in range(1, 7):
    for titre in soup.find_all(f"h{i}"):
        print(f"h{i} :", titre.get_text(strip=True))
print("\n--- PARAGRAPHES ---")
for p in soup.find_all("p"):
    print(p.get_text(strip=True))
print("\n--- IMAGES ---")
for img in soup.find_all("img"):
    src = img.get("src")
    alt = img.get("alt")
    print("src :", src, "| alt :", alt)
print("\n--- LIENS ---")
for a in soup.find_all("a"):
    href = a.get("href")
    texte = a.get_text(strip=True)
    print("texte :", texte, "| lien :", href)
print("\n--- FORMULAIRES ---")
for form in soup.find_all("form"):
    action = form.get("action")
    method = form.get("method")
    print("Action :", action)
    print("Méthode :", method)

    # Champs du formulaire
    for input_tag in form.find_all("input"):
        print(" - input :", input_tag.get("name"), "| type :", input_tag.get("type"))