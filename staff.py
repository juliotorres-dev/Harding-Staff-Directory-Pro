# Harding Staff Directory Pro
# Staff Member Class

class StaffMember:

    # Constructor: initializes the attributes of each staff member
    def __init__(self, name, position, building, room, phone,
                 department, staff_id=None):

        self.name = name
        self.position = position
        self.building = building
        self.room = room
        self.phone = phone
        self.department = department

        # The ID is optional because SQLite generates it for new records
        self.staff_id = staff_id

    # Displays the staff member's information in an organized format
    def display(self):
        print("-" * 50)

        # Displays the ID only if the object has an assigned ID
        if self.staff_id is not None:
            print(f"{'ID:':<15}{self.staff_id}")

        print(f"{'Name:':<15}{self.name}")
        print(f"{'Position:':<15}{self.position}")
        print(f"{'Building:':<15}{self.building}")
        print(f"{'Room:':<15}{self.room}")
        print(f"{'Phone:':<15}{self.phone}")
        print(f"{'Department:':<15}{self.department}")
        print("-" * 50)

    # Returns the six staff attributes as a tuple to pass them
    # as parameters to SQLite queries
    def to_tuple(self):
        return (self.name, self.position, self.building,
                self.room, self.phone, self.department)
