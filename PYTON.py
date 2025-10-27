    #Im visiting the URL and im getting data.
    #also im calling the API for  the countries URL.

import requests 
import random 

#getting all the countries
response = requests.get("https://restcountries.com/v3.1/all?fields=name,currencies,continents")
response.raise_for_status()
countries = response .json()

    #This comment is about a list that names out all the continents. excludes Antarctica.
    #key: continents variable. Value: the continent's in the list.

continents = ["Africa",
            "Europe",
            "Asia",
            "North America",
            "South America",
            "Oceania"]  
while True: 
    print("\nwhich continent would you like to explore?")
    
    for i, continent in enumerate(continents, start=1):
        print(f"{i}. {continent}")  

    print('type "exit" to quit')
    choice = input ("Enter your choice (1-6):")

    if choice.lower() == 'exit':
        break

    if not choice.isdigit():
        print('please enter a valid number between 1-6')
        continue
            
    index = int(choice)
    if index < 1 or index > len(continents):
        print('number out of range. Try again')
        continue 

    selected_continent = continents [ index - 1 ]
    print(f'\n you choose: {selected_continent}')
#filters country's by chosen continent
    filtered = [c for c in countries if "continents" in c and selected_continent in c["continents"]]  
    
    if not filtered:
        print("No country's found in that continent.")
        continue
                
#ask how many countries to show.
    num_input = input("pick a Number between 1 and 20!:")
    if not num_input.isdigit():
        print('please enter a number')
        continue

    num = int(num_input)
    if num <1 or num > 20:
        print("Number must be between 1-20.")
        continue

    if num > len(filtered):
       num = len(filtered)

    sampled = random.sample(filtered, num)
    print('\n--- Randomly selected countries ---')
    for country in sampled:
     country_name = country["name"] ["common"]

if "currencies" in country:
    for code, info in country ["currencies"].items():
     currency_name = info.get("name", "unknown")
    print(f"country: {country_name}")
    print (f"currency: {currency_name} ({code})")
    print("------------------")
   
#get's the currency info (some countries may not have one)
#print("Invalid number!, please enter number 1-20")
#pprint.pprint(response.json)()
#<This tells me my data structure has 2 keys: Name and currencies. Keep using the (currencies) name. DONT USE!!!: CURRENCY>
