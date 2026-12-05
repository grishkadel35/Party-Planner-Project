# Party Planner Project - 2N
# Grish Kadel


def calculate_per_person_share(total_cost: float, guest_count: int) -> float:
    if guest_count <= 0:
        raise ValueError("Guest count must be greater than zero to calculate per person share.")
    return round(total_cost / guest_count, 2)


def display_party_summary(guest_count: int, pizza_count: int, drink_count: int, total_cost: float, cost_per_person: float) -> None:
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
    

# ==============================
# Project #2
# ==============================


def display_scheduler_menu() -> str:
    print("=" * 30)
    print("     TIMELINE MANAGER")
    print("=" * 30)
    print("1. Add")
    print("2. View")
    print("3. Sort")
    print("4. Delete")
    print("5. Quit")

    choice = input("Enter your choice (1-5): ").strip()
    while choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice. Please enter a number from 1 to 5.")
        choice = input("Enter your choice (1-5): ").strip()
    return choice


def generate_agenda_summary(schedule_list: list, event_name: str) -> None:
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
            print(f"{number}. {item['time']} - {item['activity']} (Host: {item['host']})")
            number += 1
        print("-" * 30)
        print(f"First event: {schedule_list[0]['activity']} at {schedule_list[0]['time']}")
        print(f"Last event:  {schedule_list[-1]['activity']} at {schedule_list[-1]['time']}")
    print("=" * 30)


def save_timeline_to_file(schedule_list: list, filename: str) -> None:
    file = open(filename, "w")
    for item in schedule_list:
        file.write(f"{item['time']} - {item['activity']} (Host: {item['host']})\n")
    file.close()
    print(f"Timeline saved to {filename}")
