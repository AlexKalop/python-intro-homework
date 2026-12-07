import requests

url = "https://api.agify.io/?name=michael"

response = requests.get(url)
data = response.json()

print("Name:",data.get('name','Not available'))
print("Predicted age:",data.get('age','Not available'))
print("Birthday:",data.get('birthday','Not available'))
