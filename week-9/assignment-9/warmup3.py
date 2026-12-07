import requests
import os

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit() 
headers = {"Authorization": f"Bearer {API_KEY}"}
url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
response = requests.get(url, headers=headers)
data =response.json()
countries = data["data"]["objects"]
print(len(countries))
for item in countries[:10]:
    print(item["names"]["common"])
