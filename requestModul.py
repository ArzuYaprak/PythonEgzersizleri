import requests

regions_URL = "https://data.police.uk/api/forces"
response = requests.get(regions_URL)
#print(response.status_code)
#print(help(response))

response = response.json()
print(response)