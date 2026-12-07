import requests

url= "https://thisurldoesnotexist.example.com"

try:
    response = requests.get(url)
    response.raise_for_status()
    if response.status_code !=200:
        print("Error: Connection successful but empty or incomplete response.")
except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")
