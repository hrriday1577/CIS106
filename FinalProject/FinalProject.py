# =====================================================================
# CIS 106 Final Project - Dog Rescue Application
#
# What this program does (in plain terms):
#   A dog rescue group needs a simple way to keep track of every dog
#   it takes in. This program lets a volunteer add a dog (name, breed,
#   age and weight), see all dogs in a neat table, search for a dog by
#   name, remove a dog that has been adopted, and save the list to a
#   file so nothing is lost when the program closes. The next time the
#   program starts, it loads the saved dogs automatically.
#
# How the data is stored:
#   Each dog is a dictionary, for example
#       {"name": "Josh", "breed": "Beagle", "age": 3, "weight": 25.0}
#   and all dogs are kept together in a list.
#
# Files used:
#   dogs.txt        - the saved dog data (one dog per line), loaded at start
#   dog_report.txt  - a readable table of all dogs, written when saving
# =====================================================================
import os

DATA_FILE = "dogs.txt"
REPORT_FILE = "dog_report.txt"


def load_dogs():
    """Read dogs.txt (if it exists) and return the dogs as a list of
    dictionaries. If the file does not exist yet, return an empty list."""
    dogs = []
    if os.path.exists(DATA_FILE):
        data_file = open(DATA_FILE, "r")
        for line in data_file:
            parts = line.strip().split(",")
            if len(parts) == 4:
                dogs.append({"name": parts[0], "breed": parts[1],
                             "age": int(parts[2]), "weight": float(parts[3])})
        data_file.close()
    return dogs


def menu():
    """Show the menu and return the option the user picks as a string."""
    print()
    print("=" * 34)
    print("   Dog Rescue - Main Menu")
    print("=" * 34)
    print("  1. Add a Dog")
    print("  2. View Dogs")
    print("  3. Find Dog")
    print("  4. Delete Dog")
    print("  5. Save Dogs to File")
    print("  6. Quit")
    return input("Choose an option (1-6): ").strip()


def get_whole_number(prompt):
    """Keep asking until the user types a whole number of 0 or more."""
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            print("  Please enter 0 or more.")
        except ValueError:
            print("  Please enter a whole number.")


def get_decimal_number(prompt):
    """Keep asking until the user types a number greater than 0."""
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("  Please enter a number greater than 0.")
        except ValueError:
            print("  Please enter a number, for example 25 or 25.5.")


def add_dog(dogs):
    """Ask for one dog's details and add the dog to the list."""
    print("\n-- Add a Dog --")
    name = input("Dog name: ").strip().title()
    while name == "":
        name = input("Name cannot be blank. Dog name: ").strip().title()
    breed = input("Dog breed: ").strip().title()
    age = get_whole_number("Age (years): ")
    weight = get_decimal_number("Weight (lbs): ")
    dogs.append({"name": name, "breed": breed, "age": age, "weight": weight})
    print(f"{name} was added. The rescue now has {len(dogs)} dog(s).")


def format_table(dogs):
    """Return all dogs as a list of lines that form an aligned table."""
    lines = [f"{'#':<4}{'Name':<12}{'Breed':<20}{'Age':>5}{'Weight':>10}",
             "-" * 51]
    for number in range(len(dogs)):
        dog = dogs[number]
        lines.append(f"{number + 1:<4}{dog['name']:<12}{dog['breed']:<20}"
                     f"{dog['age']:>5}{dog['weight']:>10.1f}")
    return lines


def view_dogs(dogs):
    """Print every dog in a table, or a message if there are none."""
    print("\n-- View Dogs --")
    if len(dogs) == 0:
        print("No dogs have been added yet.")
        return
    for line in format_table(dogs):
        print(line)
    print(f"Total dogs: {len(dogs)}")


def find_dog_index(dogs, name):
    """Return the position of the dog with this name (any capitalization),
    or -1 if no dog has that name."""
    for index in range(len(dogs)):
        if dogs[index]["name"].lower() == name.lower():
            return index
    return -1


def find_dog(dogs):
    """Ask for a name and show that dog's details, or say it was not found."""
    print("\n-- Find Dog --")
    name = input("Enter the dog's name to search for: ").strip()
    index = find_dog_index(dogs, name)
    if index == -1:
        print(f"Sorry, no dog named '{name}' was found.")
    else:
        dog = dogs[index]
        print(f"Found: {dog['name']} | Breed: {dog['breed']} | "
              f"Age: {dog['age']} | Weight: {dog['weight']:.1f} lbs")


def delete_dog(dogs):
    """Ask for a name and remove that dog from the list (for example,
    when the dog has been adopted)."""
    print("\n-- Delete Dog --")
    name = input("Enter the name of the dog to delete: ").strip()
    index = find_dog_index(dogs, name)
    if index == -1:
        print(f"No dog named '{name}' was found, so nothing was deleted.")
    else:
        removed = dogs.pop(index)
        print(f"{removed['name']} was removed. {len(dogs)} dog(s) left.")


def save_dogs(dogs):
    """Write the dogs to dogs.txt (data) and dog_report.txt (readable table).
    Both files are created if they do not exist, or replaced if they do."""
    data_file = open(DATA_FILE, "w")
    for dog in dogs:
        data_file.write(f"{dog['name']},{dog['breed']},{dog['age']},{dog['weight']}\n")
    data_file.close()

    report_file = open(REPORT_FILE, "w")
    report_file.write("Dog Rescue - Dog Report\n\n")
    for line in format_table(dogs):
        report_file.write(line + "\n")
    report_file.write(f"Total dogs: {len(dogs)}\n")
    report_file.close()
    print(f"\nSaved {len(dogs)} dog(s) to {DATA_FILE} and {REPORT_FILE}.")


def main():
    """Start the application: load saved dogs, then keep showing the menu
    and running the chosen option until the user quits."""
    dogs = load_dogs()
    print("Welcome to the Dog Rescue application!")
    print(f"{len(dogs)} dog(s) loaded from {DATA_FILE}.")

    choice = menu()
    while choice != "6":
        if choice == "1":
            add_dog(dogs)
        elif choice == "2":
            view_dogs(dogs)
        elif choice == "3":
            find_dog(dogs)
        elif choice == "4":
            delete_dog(dogs)
        elif choice == "5":
            save_dogs(dogs)
        else:
            print("Invalid option. Please choose a number from 1 to 6.")
        choice = menu()

    save_dogs(dogs)
    print("Goodbye! Thank you for helping the dogs.")


main()
