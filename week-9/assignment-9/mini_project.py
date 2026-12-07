import requests
import os

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()
headers = {"Authorization": f"Bearer {API_KEY}"}
url = "https://api.restcountries.com/countries/v5"

def display_countries(display):
     for country in display:
        print(f"{country['name']} - Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']:,}")

def clean(raw_countries):
    cleaned = []
    for country in raw_countries:
        capital_list = country.get("capitals",[])
        capital_title = capital_list[0]["name"] if capital_list else "N/A"
        cleaned.append({
            "name": country["names"]["common"],
            "capital": capital_title,
            "region": country.get("region", "not available"),
            "population": country.get("population", 0)
        })
    return cleaned

def search_by_name(countries):
    term = input ("Search: ")
    matches = []
    for country in countries:
        if term.lower() in country["name"].lower():
            matches.append(country)

    if not matches:
            print("No matches found.")
    else:
        display_countries(matches)

def filter_by_region(countries):
    region = input("Region: ")
    area = []
    for country in countries:
         if region.lower() == country["region"].lower():
              area.append(country)
    if not area:
         print("No matches found.")
         return
    area = sorted(area, key=lambda country: country["population"], reverse=True)
    display_countries(area)

def fetch_countries():
    all_countries = []
    offset = 0
    while True:
        params = {
            "response_fields": "names.common,capitals,region,population",
            "limit": 100,
            "offset": offset,
        }
        try:
            response = requests.get(url, headers=headers, params = params)
            response.raise_for_status()
            if response.status_code != 200:
                print("Error: Connection successful but empty or incomplete response.")
                exit()
            page = response.json() ["data"]["objects"]
            meta = response.json() ["data"]["meta"]
            all_countries.extend(page)
            if meta["more"] is not True:
                break
            offset = offset+100  
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")
            exit()    
    return all_countries

         
def main(countries):

    while True:
        print("=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ")

        if choice =="1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2, or 3.")

main(clean(fetch_countries()))