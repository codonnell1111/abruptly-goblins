# app/main.py

from .scheduler import (
    add_gamer, build_daily_frequency_table, calculate_availability,
    find_best_night, available_on_night, send_email
)

def run_game_night():
    gamers = []
    
    # Add gamers
    add_gamer({'name': 'Kimberly Warner', 'availability': ['Monday', 'Tuesday', 'Friday']}, gamers)
    add_gamer({'name': 'Thomas Nelson', 'availability': ['Tuesday', 'Thursday', 'Saturday']}, gamers)
    add_gamer({'name': 'Joyce Sellers', 'availability': ['Monday', 'Wednesday', 'Friday', 'Saturday']}, gamers)
    add_gamer({'name': 'Michelle Reyes', 'availability': ['Wednesday', 'Thursday', 'Sunday']}, gamers)
    add_gamer({'name': 'Stephen Adams', 'availability': ['Thursday', 'Saturday']}, gamers)
    add_gamer({'name': 'Joanne Lynn', 'availability': ['Monday', 'Thursday']}, gamers)
    add_gamer({'name': 'Latasha Bryan', 'availability': ['Monday', 'Sunday']}, gamers)
    add_gamer({'name': 'Crystal Brewer', 'availability': ['Thursday', 'Friday', 'Saturday']}, gamers)
    add_gamer({'name': 'James Barnes Jr.', 'availability': ['Tuesday', 'Wednesday', 'Thursday', 'Sunday']}, gamers)
    add_gamer({'name': 'Michel Trujillo', 'availability': ['Monday', 'Tuesday', 'Wednesday']}, gamers)

    # Calculate best night
    count_availability = build_daily_frequency_table()
    calculate_availability(gamers, count_availability)
    game_night = find_best_night(count_availability)
    attending = available_on_night(gamers, game_night)

    print(f"\n--- GAME NIGHT: {game_night} ---")
    send_email(attending, game_night, "Abruptly Goblins!")

    # Plan second night
    unable = [g for g in gamers if game_night not in g['availability']]
    second_availability = build_daily_frequency_table()
    calculate_availability(unable, second_availability)
    second_night = find_best_night(second_availability)
    attending_2 = available_on_night(gamers, second_night)

    print(f"\n--- SECOND GAME NIGHT: {second_night} ---")
    send_email(attending_2, second_night, "Abruptly Goblins!")
