# Party Planner Project 2 - CSc 11300 - Section 2N
# Team: Jessica Barrera Saguay, Thierno Diallo, Grish Kadel
# Run with Python 3. Use the menu for the food budget or timeline.
# The timeline stays in memory until you quit. Export it to keep a copy.
# Jessica: add_timeline_item, view_timeline, remove_timeline_item
# Thierno: sort_timeline, filter_by_host, get_validated_time
# Grish: display_scheduler_menu, generate_agenda_summary, save_timeline_to_file

import math
from datetime import datetime


# Jessica Barrera Saguay

def get_guest_count():
    """
    Handles user input and basic validation to ensure the party size is a valid, positive integer.

    Validates that the input is a positive integer number. If the number is 0 or negative it will print an error message and return 0.

    Returns:
        int: The valid guest count or 0 if it is invalid
    """
    guest_count = int(input("Enter the amount of guests planning on attending the party: "))

    if guest_count <= 0: # guest count can't be negative or 0
        print("Error: Enter a valid number of guests attending the party")
        return 0
    else:
        return guest_count

# Jessica Barrera Saguay
def calculate_pizzas(guest_count):
    """
    Estimates the total number of pizzas needed for an event based on guest count.

    Assumes an average of 2 slices per person and 8 slices per large pizza, using ceiling division to make sure enough pizzas are ordered.

    Parameters:
    guest_count (int): The number of people attending the party.

    Returns:
    int: The total rounded up number of pizzas needed.
    """
    if guest_count <= 0: # guest count can't be negative or 0
        print("Error: Can't calculate number of pizzas for negative guests")
        return 0

    avg_pizza_slices = 8 # assume this is the avg number of slices for a large pizza
    avg_slice_per_person = 2 # assume each person eats 2 slices

    total_slices = guest_count * avg_slice_per_person

    pizza_count = math.ceil(total_slices / avg_pizza_slices)

    return pizza_count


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


# Grish Kadel
def calculate_per_person_share(total_cost: float, guest_count: int) -> float:
    """Return each guest's share rounded to two decimal places."""
    if guest_count <= 0:
        raise ValueError("Guest count must be greater than zero to calculate per person share.")
    return round(total_cost / guest_count, 2)


# Grish Kadel
def display_party_summary(guest_count: int, pizza_count: int, drink_count: int, total_cost: float, cost_per_person: float) -> None:
    """Print the shopping list, total cost, and share per guest."""
    print("=" * 30)
    print("       PARTY SUMMARY")
    print("=" * 30)
    print(f"Guests:           {guest_count}")
    print("-" * 30)
    print("Shopping list:")
    print(f"  Pizzas:         {pizza_count}")
    print(f"  Drinks:         {drink_count}")
    print("-" * 30)
    print(f"Total cost:       ${total_cost:.2f}")
    print(f"Each guest owes:  ${cost_per_person:.2f}")
    print("=" * 30)

def plan_food():
    """Read party details, call the calculations, and display the summary."""
    try:
        guest_count = get_guest_count()
        if guest_count <= 0:
            return
        pizza_price = float(input("Price per pizza: $"))
        drink_price = float(input("Price per drink: $"))
        if not math.isfinite(pizza_price) or not math.isfinite(drink_price):
            print("Error: Prices must be finite numbers.")
            return
        if pizza_price < 0 or drink_price < 0:
            print("Error: Prices cannot be negative.")
            return
    except ValueError:
        print("Error: Enter a whole number of guests and numeric prices.")
        return

    try:
        pizza_count = calculate_pizzas(guest_count)
        drink_count = calculate_drinks(guest_count)
        total_cost = calculate_total_cost(pizza_count, drink_count, pizza_price, drink_price)
        if not math.isfinite(total_cost):
            print("Error: Total cost is too large.")
            return
        cost_per_person = calculate_per_person_share(total_cost, guest_count)
    except OverflowError:
        print("Error: Guest count or price is too large.")
        return
    display_party_summary(guest_count, pizza_count, drink_count, total_cost, cost_per_person)


# Jessica Barrera Saguay
def add_timeline_item(schedule_list):
    """Prompt the user for activity details and add a new item to the timeline.

    Args:
        schedule_list (list[dict]): The list of scheduled timeline items to update.
    """
    time_of_activity = get_validated_time("Enter the activity time (e.g. 6:00 PM): ")

    print("Enter the activity description")
    activity_description = input().strip()

    print("Enter the assigned person for this activity")
    assigned_person = input().strip()

    if not activity_description or not assigned_person:
        print("Enter both an activity and an assigned person.")
        return

    item = {
        "time": time_of_activity,
        "activity": activity_description,
        "assigned_to": assigned_person,
    }
    schedule_list.append(item)
    print(f"Added '{activity_description}' at {time_of_activity}.")

# Jessica Barrera Saguay
def view_timeline(schedule_list):
    """Display all planned events in the timeline as a numbered list.

    Args:
        schedule_list (list[dict]): The list of scheduled timeline items to display.
    """
    if not schedule_list:
        print("No events scheduled yet.")
        return

    print("All planned events:")
    for number, item in enumerate(schedule_list, 1):
        print(f"{number}. {item['time']} - {item['activity']} (Host: {item['assigned_to']})")

# Jessica Barrera Saguay
def remove_timeline_item(schedule_list):
    """Prompt the user for an item number and remove that item from the timeline.

    Args:
        schedule_list (list[dict]): The list of scheduled timeline items to update.
    """
    view_timeline(schedule_list)
    if not schedule_list:
        return

    try:
        remove_num = int(input("Choose an item number to delete: "))
    except ValueError:
        print("Enter a whole number.")
        return

    if remove_num < 1:  # check for a negative number
        print("Choose a number of at least 1")
        return
    if remove_num > len(schedule_list):  # chose a number greater than the number of the list
        print("Number is not in the list")
        return

    item = schedule_list.pop(remove_num - 1)
    print(f"Removed '{item['activity']}'.")


# Thierno Diallo
def _parse_time(text):
    """Convert a time like 6:00 PM into a value Python can sort."""
    return datetime.strptime(text.strip().upper(), "%I:%M %p")


# Thierno Diallo
def sort_timeline(schedule_list):
    """Sort events by time in place, putting invalid times last."""
    schedule_list.sort(key=_timeline_time)
    return schedule_list


def _timeline_time(item):
    """Return a sorting time, placing invalid entries last."""
    try:
        return _parse_time(item["time"])
    except ValueError:
        return datetime.max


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


# Grish Kadel
def display_scheduler_menu() -> str:
    """Show timeline options and return a valid choice."""
    print("=" * 30)
    print("     TIMELINE MANAGER")
    print("=" * 30)
    print("1. Add")
    print("2. View")
    print("3. Sort")
    print("4. Delete")
    print("5. Filter by host")
    print("6. Show agenda summary")
    print("7. Export timeline")
    print("8. Back to main menu")

    choice = input("Enter your choice (1-8): ").strip()
    while choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
        print("Invalid choice. Please enter a number from 1 to 8.")
        choice = input("Enter your choice (1-8): ").strip()
    return choice


# Grish Kadel
def generate_agenda_summary(schedule_list: list, event_name: str) -> None:
    """Print the agenda, including its first and last events."""
    print("=" * 30)
    print(f"  {event_name} - ITINERARY")
    print("=" * 30)
    print(f"Total scheduled blocks: {len(schedule_list)}")
    print("-" * 30)

    if len(schedule_list) == 0:
        print("No events scheduled yet.")
    else:
        number = 1
        for item in schedule_list:
            print(f"{number}. {item['time']} - {item['activity']} (Host: {item['assigned_to']})")
            number += 1
        print("-" * 30)
        print(f"First event: {schedule_list[0]['activity']} at {schedule_list[0]['time']}")
        print(f"Last event:  {schedule_list[-1]['activity']} at {schedule_list[-1]['time']}")
    print("=" * 30)


# Grish Kadel
def save_timeline_to_file(schedule_list: list, filename: str) -> None:
    """Write the timeline to a new text file."""
    try:
        with open(filename, "x", encoding="utf-8") as file:
            for item in schedule_list:
                file.write(f"{item['time']} - {item['activity']} (Host: {item['assigned_to']})\n")
    except FileExistsError:
        print("That file already exists. Choose another name.")
    except (OSError, ValueError):
        print("Could not save the timeline. Check the filename.")
    else:
        print(f"Timeline saved to {filename}")


def manage_timeline(schedule_list):
    """Handle timeline choices until the user returns to the main menu."""
    while True:
        choice = display_scheduler_menu()

        if choice == "1":
            add_timeline_item(schedule_list)
        elif choice == "2":
            view_timeline(schedule_list)
        elif choice == "3":
            sort_timeline(schedule_list)
            print("Timeline sorted by time.")
        elif choice == "4":
            remove_timeline_item(schedule_list)
        elif choice == "5":
            host = input("Host name: ")
            filter_by_host(schedule_list, host)
        elif choice == "6":
            event_name = input("Event name: ").strip() or "Party"
            sort_timeline(schedule_list)
            generate_agenda_summary(schedule_list, event_name)
        elif choice == "7":
            filename = input("Export filename (Enter for timeline.txt): ").strip() or "timeline.txt"
            sort_timeline(schedule_list)
            save_timeline_to_file(schedule_list, filename)
        else:
            return


def main():
    """Run the party planner and keep the timeline between menu visits."""
    schedule_list = []
    while True:
        print("\nPARTY PLANNER")
        print("1. Plan food and drinks")
        print("2. Manage timeline")
        print("3. Quit")
        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            plan_food()
        elif choice == "2":
            manage_timeline(schedule_list)
        elif choice == "3":
            print("Goodbye!")
            return
        else:
            print("Enter 1, 2, or 3.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
