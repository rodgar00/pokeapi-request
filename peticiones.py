import random
from pprint import pprint

import requests

api_url = "https://pokeapi.co/api/v2/pokemon/"
poke = input("Ingresa un pokemon: ")
response = requests.get(api_url+poke)

print(response.content)
pokemon = response.json()
pprint(pokemon)

movimientos_response = pokemon["moves"]
pprint(movimientos_response)

movimientos = []
for i in range(4):
    movimiento_r = movimientos_response.pop(random.randint(0,len(movimientos_response)))
    pprint(movimiento_r)
for el in pokemon:
    print(f"datos[el]: {pokemon[el]}")
    print(f"el: {el}")