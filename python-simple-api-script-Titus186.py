import requests 
import pprint

response = requests.get ('https://api.chucknorris.io/jokes/random')
response_json = response.json()

pprint.pprint(response_json)