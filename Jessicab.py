# Party Planner Project - 2N
# Jessica Barrera Saguay
# Functions: get_guest_count, calculate_pizzas(guest_count), add_timeline_item(schedule_list), view_timeline(schedule_list), remove_timeline_item(schedule_list)
import math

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

#  Project 2 new functions 
# Jessica Barrera Saguay
def add_timeline_item(schedule_list):
    """Prompt the user for activity details and add a new item to the timeline.

    Args:
        schedule_list (list[dict]): The list of scheduled timeline items to update.
    """
    print("Enter the time for the activity")
    time_of_activity = input().strip()

    print("Enter the activity description")
    activity_description = input().strip()

    print("Enter the assigned person for this activity")
    assigned_person = input().strip()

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
    i = 0
    print("All planned events:\n")
    while i < len(schedule_list):
        print(f"{i + 1}. {schedule_list[i]}")
        i += 1

# Jessica Barrera Saguay
def remove_timeline_item(schedule_list):
    """Prompt the user for an item number and remove that item from the timeline.

    Args:
        schedule_list (list[dict]): The list of scheduled timeline items to update.
    """   
    print("Choose an item number to delete")
    remove_num = int(input())
    i = 0

    if remove_num < 1:  # check for a negative number
        print("Number cannot be negative")
        return
    if remove_num > len(schedule_list):  # chose a number greater than the number of the list
        print("Number is not in the list")
        return

    schedule_list.pop(remove_num-1) # remove the item at the specified index
    i += 1


if __name__ == "__main__":
    schedule = []
    add_timeline_item(schedule)
    view_timeline(schedule)
    add_timeline_item(schedule)
    view_timeline(schedule)
    add_timeline_item(schedule)
    view_timeline(schedule)
    remove_timeline_item(schedule)
    view_timeline(schedule)
