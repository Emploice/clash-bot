from requests.exceptions import HTTPError
from dotenv import load_dotenv
from rich import print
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
    battle_log = api["items"][-1]

    opponent_tag = battle_log["opponentPlayerTag"]
    destruction = battle_log["destructionPercentage"]
    stars = battle_log["stars"]
    opponent_name = get_name(battle_log["opponentPlayerTag"])
    attack = battle_log["attack"]

    available_resources = battle_log["availableLoot"]

    available_gold = get_loot(available_resources, "Gold") or 0
    available_elixir = get_loot(available_resources, "Elixir") or 0
    available_dark_elixir = get_loot(available_resources, "DarkElixir") or 0

    looted_resources = battle_log["lootedResources"]

    looted_gold = get_loot(looted_resources, "Gold") or 0
    looted_elixir = get_loot(looted_resources, "Elixir") or 0
    looted_dark_elixir = get_loot(looted_resources, "DarkElixir") or 0

    percent_looted_gold = get_percent(looted_gold, available_gold)
    percent_looted_elixir = get_percent(looted_elixir, available_elixir)
    percent_looted_dark_elixir = get_percent(looted_dark_elixir, available_dark_elixir)

    print("")
    print(50* "[#4C8CE4]=[/#4C8CE4]")

    if attack == True:
        print(f"Attacked: [#C44A3A]{opponent_name}[/#C44A3A] [#393E46]({opponent_tag})[/#393E46]" ) 

    if attack == False:
        print(f"Defended: [#C44A3A]{opponent_name}[/#C44A3A] [#393E46]({opponent_tag})[/#393E46]")

    print(50* "[#4C8CE4]=[/#4C8CE4]")
    
    if destruction < 25:
        print(f"Destruction: [#C44A3A]{destruction}%[/#C44A3A]")
    elif destruction < 75:
        print(f"Destruction: [#d5c288]{destruction}%[/#d5c288]")
    elif destruction > 75: 
        print(f"Destruction: [#6FAF4F]{destruction}%[/#6FAF4F]")

    if stars == 0:
        print("Stars: [#393E46]★ ★ ★[/#393E46]")
    if stars == 1:
        print("Stars: [#d5c288]★ [/#d5c288][#393E46]★ ★[#393E46]")
    if stars == 2:
        print("Stars: [#d5c288]★ ★[/#d5c288][#393E46] ★[#393E46]")
    if stars == 3: 
        print("Stars: [#d5c288]★ ★ ★[/#d5c288]")
    
    print(50* "[#4C8CE4]=[/#4C8CE4]")

    print(f"{'Resource':<15}{'Available':>10}{'Looted':>13}{'%':>11}")

    print(50* "[#4C8CE4]-[/#4C8CE4]")

    if percent_looted_gold < 25:
        print(f"Gold: [#393E46]{available_gold:>19,}{looted_gold:>13,}[/#393E46][#C44A3A]{percent_looted_gold:>10}%[#C44A3A]")
    elif percent_looted_gold < 75:
        print(f"Gold: [#393E46]{available_gold:>19,}{looted_gold:>13,}[/#393E46][#d5c288]{percent_looted_gold:>10}%[#d5c288]")
    elif percent_looted_gold > 75:
        print(f"Gold: [#393E46]{available_gold:>19,}{looted_gold:>13,}[/#393E46][#6FAF4F]{percent_looted_gold:>10}%[#6FAF4F]")

    if percent_looted_elixir < 25:
        print(f"Elixir: [#393E46]{available_elixir:>17,}{looted_elixir:>13,}[/#393E46][#C44A3A]{percent_looted_elixir:>10}%[#C44A3A]")
    elif percent_looted_elixir < 75:
        print(f"Elixir: [#393E46]{available_elixir:>17,}{looted_elixir:>13,}[/#393E46][#d5c288]{percent_looted_elixir:>10}%[#d5c288]")
    elif percent_looted_elixir > 75:
        print(f"Elixir: [#393E46]{available_elixir:>17,}{looted_elixir:>13,}[/#393E46][#6FAF4F]{percent_looted_elixir:>10}%[#6FAF4F]")

    if percent_looted_dark_elixir < 25:
        print(f"D Elixir: [#393E46]{available_dark_elixir:>15,}{looted_dark_elixir:>13,}[/#393E46][#C44A3A]{percent_looted_dark_elixir:>10}%[#C44A3A]")
    elif percent_looted_dark_elixir < 75:
        print(f"D Elixir: [#393E46]{available_dark_elixir:>15,}{looted_dark_elixir:>13,}[/#393E46][#d5c288]{percent_looted_dark_elixir:>10}%[#d5c288]")
    elif percent_looted_dark_elixir > 75:
        print(f"D Elixir: [#393E46]{available_dark_elixir:>15,}{looted_dark_elixir:>13,}[/#393E46][#6FAF4F]{percent_looted_dark_elixir:>10}%[#6FAF4F]")

    print(50* "[#4C8CE4]=[/#4C8CE4]")
    print("")

print_battle_log("#9UJYJGLPJ")

