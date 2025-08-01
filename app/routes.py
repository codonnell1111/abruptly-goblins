from flask import Blueprint, render_template, request, redirect, url_for, flash
from .scheduler import (
    add_gamer, build_availability_table, calculate_availability,
    find_best_night, available_on_night,
    load_gamers, save_gamers
)

main = Blueprint('main', __name__)

@main.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        availability = request.form.getlist("availability")

        if name and availability:
            availability_with_times = {}
            for day in availability:
                selected_time = request.form.get(f"time_{day}")
                if selected_time:
                    availability_with_times[day] = selected_time

            if not availability_with_times:
                flash("Please select at least one day with a time.", "error")
                return redirect(url_for("main.index"))

            gamers = load_gamers()
            new_gamer = {"name": name.strip(), "availability": availability_with_times}
            add_gamer(new_gamer, gamers)
            save_gamers(gamers)
            flash(f"{name.strip()} added!", "success")
        else:
            flash("Please provide a name and at least one availability.", "error")

        return redirect(url_for("main.index"))

    # ---- GET request below ----
    gamers = load_gamers()

    # Best day+time combo
    table = build_availability_table()
    calculate_availability(gamers, table)
    best_combo = find_best_night(table)
    attending = available_on_night(gamers, best_combo)

    # Second best combo
    gamers_unavailable = [g for g in gamers if g not in attending]
    second_table = build_availability_table()
    calculate_availability(gamers_unavailable, second_table)
    second_combo = find_best_night(second_table)
    attending_second = available_on_night(gamers, second_combo)

    return render_template(
        "index.html",
        gamers=gamers,
        best_combo=best_combo,
        second_combo=second_combo,
        attending=attending,
        attending_second=attending_second
    )
