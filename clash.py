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
    for r in resources:
        if r["name"] == name:
            return r["amount"]
        
    return None


def get_percent(looted, available):
    if looted:
        return int(looted / available * 100)
    else:
        return 0


def print_battle_log(player_tag):
    api = get_battle_log(player_tag)
    battle = api["items"][-1]

    opponent = battle["opponentPlayerTag"]
    destruction = battle["destructionPercentage"]
    stars = battle["stars"]
    name = get_name(battle["opponentPlayerTag"])

    available_resources = battle["availableLoot"]

    available_gold = get_loot(available_resources, "Gold") or 0
    available_elixir = get_loot(available_resources, "Elixir") or 0
    available_dark_elixir = get_loot(available_resources, "DarkElixir") or 0

    looted_resources = battle["lootedResources"]

    looted_gold = get_loot(looted_resources, "Gold") or 0
    looted_elixir = get_loot(looted_resources, "Elixir") or 0
    looted_dark_elixir = get_loot(looted_resources, "DarkElixir") or 0

    percent_looted_gold = get_percent(looted_gold, available_gold)
    percent_looted_elixir = get_percent(looted_elixir, available_elixir)
    percent_looted_dark_elixir = get_percent(looted_dark_elixir, available_dark_elixir)

    print(f"----------< Attacked: {name} >----------")
    print(f"Opponent: {opponent}")
    print(f"Destruction: {destruction}%")
    print(f"Stars: {stars}")
    print(f"----------< Resources Stolen >----------")
    print(f"Available Gold: {available_gold:>16} || Looted Gold: {looted_gold:>16} || Percent Looted {percent_looted_gold}%")
    print(f"Available Elixir: {available_elixir:>14} || Looted Elixir: {looted_elixir:>14} || Percent Looted {percent_looted_elixir}%")
    print(f"Available Dark Elixir: {available_dark_elixir:>9} || Looted Dark Elixir: {looted_dark_elixir:>9} || Percent Looted {percent_looted_dark_elixir}%")
    print(">----------------------------------------<")

print_battle_log("#9UJYJGLPJ")