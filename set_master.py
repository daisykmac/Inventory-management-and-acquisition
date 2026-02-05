#create new set
def create_set():
    name = input("Enter a name for the new set: ")
    sets[name] = []
    print(f"Set '{name}' created.")
#add card to a specific set
def add_card(set_name):
    if set_name in sets:
        card = input(f"Enter card to add to '{set_name}': ")
        sets[set_name].append({"card": card, "obtained": False})
        print(f"'{card}' added to '{set_name}'.")
    else:
        print("Set not found.")
#acquisiton action
def mark_card_obtained(set_name):
    if set_name in sets:
        print(f"Cards in '{set_name}':")
        for i, card_data in enumerate(sets[set_name]):
            status = "Obtained" if card_data["obtained"] else "Unobtained"
            print(f"{i+1}. {card_data['card']} ({status})")
        
        try:
            card_index = int(input("Enter the number of the card to mark as obtained: ")) - 1
            if 0 <= card_index < len(sets[set_name]):
                sets[set_name][card_index]["obtained"] = True
                print("Card marked as obtained.")
            else:
                print("Invalid card number.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    else:
        print("Set not found.")

#unobtained list
def print_unobtained_cards(set_name):
    if set_name in sets:
        unobtained_cards = [card_data["card"] for card_data in sets[set_name] if not card_data["obtained"]]
        if unobtained_cards:
            print(f"Unobtained cards in '{set_name}':")
            for card in unobtained_cards:
                print(f"- {card}")
        else:
            print(f"All cards in '{set_name}' are obtained.")
    else:
        print("Set not found.")
#view sets
def display_sets():
    """Displays all existing sets."""
    if sets:
        print("Your Sets:")
        for name in sets.keys():
            print(f"- {name}")
    else:
        print("No sets created yet.")

# Main program loop
sets = {} # Storing sets

while True:
    print("\n--- Set Master ---")
    print("1. Create New Set")
    print("2. Add Card to Set")
    print("3. Mark Card as Obtained")
    print("4. Print Unobtained Cards")
    print("5. Display All Sets")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        create_set()
    elif choice == '2':
        display_sets()
        name = input("Enter the name of the set to add to: ")
        add_card(name)
    elif choice == '3':
        display_sets()
        name = input("Enter the name of the set to mark an card in: ")
        mark_card_obtained(name)
    elif choice == '4':
        display_sets()
        name = input("Enter the name of the set to print unobtained cards from: ")
        print_unobtained_cards(name)
    elif choice == '5':
        display_sets()
    elif choice == '6':
        print("Exiting Set Master...")
        break
    else:
        print("Invalid choice. Please try again.")