import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

url = "https://en.wikipedia.org/wiki/Lists_of_Olympic_medalists"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

sports_links = []

for link in soup.find_all("a"):
    href = link.get("href")
    if href and href.startswith("/wiki/List_of_Olympic_medalists_in_"):
        full_url = "https://en.wikipedia.org" + href
        sport_name = link.text.strip()
        sports_links.append((sport_name, full_url))

sports_links = list(set(sports_links))

all_data = []

for sport_name, sport_url in sports_links:
    print(f"Fetching data for: {sport_name}")
    
    sport_response = requests.get(sport_url, headers=headers)
    sport_soup = BeautifulSoup(sport_response.text, "html.parser")
    
    table = sport_soup.find('table', class_='wikitable')
    
    if table:
        for tr in table.find_all('tr')[1:]:
            cells = tr.find_all(['td', 'th'])
            row_data = [cell.text.strip() for cell in cells]
            
            if len(row_data) > 0:
                row_data.insert(0, sport_name)
                all_data.append(row_data)
                
    time.sleep(2)

df = pd.DataFrame(all_data)

df.to_csv("olympic_medals.csv", index=False, encoding="utf-8")
print("✅ Scraping Done! Data saved to olympic_medals.csv")