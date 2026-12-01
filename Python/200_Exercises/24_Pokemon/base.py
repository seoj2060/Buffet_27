import requests

print()

information = input("Which pokemon do you want to see the imformation: ")
print()

pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/" + information).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer



print("Name: " + pokemon["name"])
print("Height: " + str(pokemon["height"]))
print("Base Experience: " + str(pokemon["base_experience"]))
print("Weight: " + str(pokemon["weight"]))
print("Abilities 1: " + pokemon["abilities"][0]["ability"]["name"])
print("Abilities 2: " + pokemon["abilities"][1]["ability"]["name"])
print("Abilities 3: " + pokemon["abilities"][2]["ability"]["name"])
print()