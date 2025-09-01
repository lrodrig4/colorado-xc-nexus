import requests
from bs4 import BeautifulSoup
import json

# --- Configuration ---
# Set the number of athletes you want to scrape.
# MileSplit pages have 50 athletes, so this number should be a multiple of 50.
RANKINGS_LIMIT = 250

BASE_URLS = {
    "boys": "https://co.milesplit.com/rankings/events/high-school-boys/cross-country/5000m",
    "girls": "https://co.milesplit.com/rankings/events/high-school-girls/cross-country/5000m"
}
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# --- Main Scraping Function ---
def scrape_rankings(gender, url, limit):
    """
    Scrapes rankings for a specific gender from MileSplit, handling pagination.
    """
    print(f"--- Starting scrape for {gender.upper()} ---")
    athletes = []
    page = 1
    
    while len(athletes) < limit:
        # Construct the URL for the current page
        paginated_url = f"{url}?page={page}"
        print(f"Scraping page {page}: {paginated_url}")
        
        try:
            response = requests.get(paginated_url, headers=HEADERS)
            response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)
        except requests.exceptions.RequestException as e:
            print(f"Error fetching page {page}: {e}")
            break

        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find the main rankings table
        table = soup.find('table', class_='rankings-table')
        if not table:
            print(f"No rankings table found on page {page}. Ending scrape.")
            break
            
        rows = table.find('tbody').find_all('tr')
        if not rows:
            print(f"No more athletes found on page {page}. Ending scrape for {gender}.")
            break

        for row in rows:
            if len(athletes) >= limit:
                break

            cells = row.find_all('td')
            if len(cells) > 4:
                try:
                    rank = cells[0].text.strip()
                    name = cells[1].find('a').text.strip()
                    grade = cells[2].text.strip()
                    school = cells[3].find('a').text.strip()
                    time = cells[4].find('a').text.strip()

                    athlete_data = {
                        "rank": rank,
                        "name": name,
                        "grade": grade,
                        "school": school,
                        "time": time
                    }
                    athletes.append(athlete_data)
                except AttributeError:
                    # Skip rows that don't have the expected structure (e.g., ads, malformed data)
                    continue

        page += 1

    print(f"Finished scraping for {gender}. Found {len(athletes)} athletes.")
    return athletes

# --- Script Execution ---
if __name__ == "__main__":
    all_rankings = {}
    
    # Scrape data for both boys and girls
    all_rankings['boys'] = scrape_rankings('boys', BASE_URLS['boys'], RANKINGS_LIMIT)
    all_rankings['girls'] = scrape_rankings('girls', BASE_URLS['girls'], RANKINGS_LIMIT)

    # Save the combined data to a JSON file
    output_filename = 'rankings_data.json'
    with open(output_filename, 'w') as f:
        json.dump(all_rankings, f, indent=4)

    print(f"\n✅ Success! All data saved to '{output_filename}'")
    print(f"Next steps:")
    print(f"1. Open '{output_filename}' and copy its contents.")
    print(f"2. Open 'index.html' and paste the contents into the 'rankingsData' variable.")

E 