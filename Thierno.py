# Party Planner Project - 2N
# Thierno Diallo
# Project 1: calculate_drinks, calculate_total_cost
# Project 2: sort_timeline, filter_by_host, get_validated_time

from datetime import datetime

# Thierno Diallo
def calculate_drinks(guest_count):
    """Return the number of drinks needed, assuming two per guest."""
    if guest_count <= 0:
        print("Error: Enter a valid number of guests attending the party")
        return 0

    avg_drinks_per_person = 2
    drink_count = guest_count * avg_drinks_per_person
    return drink_count


# Thierno Diallo
def calculate_total_cost(pizza_count, drink_count, pizza_price, drink_price):
    """Return the total cost of pizzas and drinks."""
    pizza_cost = pizza_count * pizza_price
    drink_cost = drink_count * drink_price
    total_cost = pizza_cost + drink_cost
    return total_cost


# Thierno Diallo
def _parse_time(text):
    """Convert a time like 6:00 PM into a value Python can sort."""
    return datetime.strptime(text.strip().upper(), "%I:%M %p")


# Thierno Diallo
def sort_timeline(schedule_list):
    """Sort events by time in place, putting invalid times last."""
    timed_items = []
    invalid_items = []

    for item in schedule_list:
        try:
            time = _parse_time(item["time"])
        except ValueError:
            invalid_items.append(item)
        else:
            timed_items.append((time, item))

    timed_items.sort(key=lambda entry: entry[0])
    schedule_list[:] = [item for time, item in timed_items] + invalid_items
    return schedule_list


# Thierno Diallo
def filter_by_host(schedule_list, target_host):
    """Print events assigned to the given host, ignoring capitalization."""
    host = target_host.strip().lower()
    found = False

    for item in schedule_list:
        if item["assigned_to"].strip().lower() == host:
            print(f"{item['time']} - {item['activity']} ({item['assigned_to']})")
            found = True

    if not found:
        print("No activities found for that host.")


# Thierno Diallo
def get_validated_time(prompt_text):
    """Ask for a valid 12-hour time and return it as text."""
    while True:
        text = input(prompt_text)
        try:
            time = _parse_time(text)
        except ValueError:
            print("Enter a time like 6:00 PM.")
        else:
            return time.strftime("%I:%M %p").lstrip("0")
