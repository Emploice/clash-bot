from requests.exceptions import HTTPError
from dotenv import load_dotenv
import requests
import os

load_dotenv()
API_TOKEN = os.getenv("API_TOKEN")
BASE_URL = os.getenv("BASE_URL")

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Accept": "application/json"
    
}

def get_player_tag(player_tag):
    if player_tag[0] == "#":
        tag = "%23" + player_tag[1:]

        return tag
    else:
        raise ValueError("Tag must start with #")

def get_battle_log(player_tag):
    tag = get_player_tag(player_tag)
    response = requests.get(f"{BASE_URL}/players/{tag}/battlelog", headers=headers)

    try:
        response.raise_for_status()
    except HTTPError as e:
        print(f"API error: {e}")
        return None
    
    return response.json()

def get_name(player_tag):
    tag = get_player_tag(player_tag)
    response = requests.get(f"{BASE_URL}/players/{tag}", headers=headers)

    try:
        response.raise_for_status()
    except HTTPError as e:
        print(f"API error: {e}")
        return None
    
    return response.json()["name"]

def get_loot(resources, name):
    


def print_battle_log(player_tag):
    api = get_battle_log(player_tag)
    battle = api["items"][-2]

    opponent = battle["opponentPlayerTag"]
    destruction = battle["destructionPercentage"]
    stars = battle["stars"]
    name = get_name(battle["opponentPlayerTag"])

    looted_resources = battle["lootedResources"]
    looted_elixir = looted_resources[0]
    looted_gold = looted_resources[1]
    looted_dark_elixir = looted_resources[2]

    available_resources = battle["availableLoot"]
    available_gold = available_resources[1]
    available_elixir = available_resources[2]
    available_dark_elixir = available_resources[3]

    procent_looted_gold = int(looted_gold["amount"] / available_gold["amount"] * 100)
    procent_looted_elixir = int(looted_elixir["amount"] / available_elixir["amount"] * 100)
    procent_looted_dark_elixir = int(looted_dark_elixir["amount"] / available_dark_elixir["amount"] * 100)

    print(f"----------< Attacked: {name} >----------")
    print(f"Opponent: {opponent}")
    print(f"Destruction: {destruction}%")
    print(f"Stars: {stars}")
    print(f"----------< Resources Stolen >----------")
    print(f"Avalable Gold: {available_gold["amount"]:>16} || Looted Gold: {looted_gold["amount"]:>16} || Procent Looted {procent_looted_gold}%")
    print(f"Avalable Elixir: {available_elixir["amount"]:>14} || Looted Elixir: {looted_elixir["amount"]:>14} || Procent Looted {procent_looted_elixir}%")
    print(f"Avalable Dark Elixir: {available_dark_elixir["amount"]:>9} || Looted Dark Elixir: {looted_dark_elixir["amount"]:>9} || Procent Looted {procent_looted_dark_elixir}%")
    print(">----------------------------------------<")




print_battle_log("#9UJYJGLPJ")