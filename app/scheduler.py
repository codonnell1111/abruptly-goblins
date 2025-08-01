import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "gamers.json")

def load_gamers():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_gamers(gamers_list):
    with open(DATA_FILE, "w") as f:
        json.dump(gamers_list, f, indent=2)

# app/scheduler.py

form_email = """
Dear {name},

The Sorcery Society is happy to host "{game}" night and wishes you will attend. Come by on {day_of_week} and have a blast!

Magically Yours,
the Sorcery Society
"""

def add_gamer(gamer, gamers_list):
    if "name" in gamer and "availability" in gamer:
        gamers_list.append(gamer)

def build_availability_table():
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    times = ["5:00PM", "7:00PM", "9:00PM"]
    return {f"{day} @ {time}": 0 for day in days for time in times}

def calculate_availability(gamers_list, availability_table):
    for gamer in gamers_list:
        for day, time in gamer['availability'].items():
            key = f"{day} @ {time}"
            if key in availability_table:
                availability_table[key] += 1

def find_best_night(availability_table):
    return max(availability_table, key=availability_table.get)

def available_on_night(gamers_list, day_time_combo):
    day, time = day_time_combo.split(" @ ")
    return [g for g in gamers_list if g['availability'].get(day) == time]

def send_email(gamers_who_can_attend, day, time, game):
    for gamer in gamers_who_can_attend:
        print(form_email.format(name=gamer["name"], day_of_week=day, game=game))
