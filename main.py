# Harding Staff Directory Pro
# By Julio Torres
# IS-2100 Final Project
# Fall 2026

# Imports the database functions used by the main program
from database import (
    initialize_database,
    insert_staff,
    get_all_staff,
    search_staff,
    get_staff_by_id,
    update_staff_record,
    delete_staff_record
)

from staff import StaffMember
from reports import display_statistics  # Imports the staff statistics function


# Displays the available options in the main menu
def display_menu():
    print("\n" + "=" * 50)
    print("HARDING STAFF DIRECTORY PRO".center(50))
    print("=" * 50)
    print("1. Add staff member")
    print("2. Search staff member by name")
    print("3. View all staff")
    print("4. Search by building")
    print("5. Search by department")
    print("6. Search by position")
    print("7. Update staff information")
    print("8. Delete staff member")
    print("9. Staff statistics")
    print("10. Exit")
    print("=" * 50)


def get_valid_input(prompt):
    while True:
        value = input(prompt).strip()

        # Prevents the user from entering an empty value
        if value != "":
            return value

        print("This field cannot be empty. Please try again.")


def add_staff():
    print("\n--- ADD STAFF MEMBER ---")

    name = get_valid_input("Enter name: ")
    position = get_valid_input("Enter position: ")
    building = get_valid_input("Enter building: ")
    room = get_valid_input("Enter room number: ")
    phone = get_valid_input("Enter phone number: ")
    department = get_valid_input("Enter department: ")

    # Creates an object using the information entered by the user
    member = StaffMember(name, position, building,
                         room, phone, department)

    if insert_staff(member):
        print("Staff member added successfully!")
    else:
        print("Unable to add staff member.")


# Displays all registered staff members and checks if records are available
def view_all_staff():
    print("\n--- ALL STAFF MEMBERS ---")

    members = get_all_staff()

    # Returns False if a database error occurred
    if members is None:
        return False

    # Returns False if the database contains no staff members
    if len(members) == 0:
        print("No staff members registered.")
        return False

    for member in members:
        member.display()

    print(f"Total staff members: {len(members)}")

    return True  # Indicates that staff records are available


def find_staff(field):
    print(f"\n--- SEARCH BY {field.upper()} ---")

    keyword = get_valid_input(f"Enter {field}: ")

    # Passes the selected field and search keyword to the database
    members = search_staff(field, keyword)

    # None indicates that a database error occurred
    if members is None:
        return

    if len(members) == 0:
        print("No matching staff members found.")
        return

    for member in members:
        member.display()

    print(f"Total matching staff members: {len(members)}")


# Requests and validates a positive integer ID
def get_valid_id():
    while True:
        try:
            staff_id = int(input("Enter staff ID: ").strip())

            if staff_id > 0:
                return staff_id

            print("ID must be greater than zero.")

        except ValueError:
            # Handles inputs that cannot be converted into integers
            print("Invalid ID. Please enter a whole number.")


# Allows the user to keep the current value or enter a new one
def get_updated_value(field, current_value):
    new_value = input(f"{field} [{current_value}]: ").strip() # Displays the current value, requests a new value, and removes leading and trailing spaces

    # Pressing Enter without typing keeps the original information
    if new_value == "":
        return current_value

    return new_value


# Allows the user to select and update an existing staff member
def update_staff():
    print("\n--- UPDATE STAFF INFORMATION ---")

    # Stops the operation if no staff records are available
    if not view_all_staff():
        return

    staff_id = get_valid_id()
    member = get_staff_by_id(staff_id)

    if member is None:
        print("Staff member could not be found.")
        return

    member.display()

    print("Press Enter to keep the current value.")

    # Updates the object's attributes using the user's input
    member.name = get_updated_value("Name", member.name)
    member.position = get_updated_value("Position", member.position)
    member.building = get_updated_value("Building", member.building)
    member.room = get_updated_value("Room", member.room)
    member.phone = get_updated_value("Phone", member.phone)
    member.department = get_updated_value("Department", member.department)

    # Saves the updated object information to the database
    if update_staff_record(member):
        print("Staff member updated successfully!")
    else:
        print("Unable to update staff member.")


# Allows the user to select and delete a staff member
def delete_staff():
    print("\n--- DELETE STAFF MEMBER ---")

    # Stops the operation if no staff records are available
    if not view_all_staff():
        return

    staff_id = get_valid_id()
    member = get_staff_by_id(staff_id)

    if member is None:
        print("Staff member could not be found.")
        return

    member.display()

    # Requests confirmation before permanently deleting a record
    while True:
        confirmation = input("Are you sure? (yes/no): ").strip().lower()

        if confirmation == "yes":

            if delete_staff_record(staff_id):
                print("Staff member deleted successfully!")
            else:
                print("Unable to delete staff member.")

            break

        elif confirmation == "no":
            print("Deletion canceled.")
            break

        else:
            print("Please enter yes or no.")


def main():

    # Stops the program if the database cannot be initialized
    if not initialize_database():
        return

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_staff()

        elif choice == "2":
            find_staff("name")

        elif choice == "3":
            view_all_staff()

        elif choice == "4":
            find_staff("building")

        elif choice == "5":
            find_staff("department")

        elif choice == "6":
            find_staff("position")

        elif choice == "7":
            update_staff()

        elif choice == "8":
            delete_staff()

        elif choice == "9":
            display_statistics()  # Calls the function from the reports module

        elif choice == "10":
            print("Thank you for using Harding Staff Directory Pro!")
            break

        else:
            print("Invalid choice. Please try again.")


# Runs main() only when this file is executed directly
if __name__ == "__main__":
    main()