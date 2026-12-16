# Harding Staff Directory Pro
# Staff Statistics

from database import get_all_staff  # Imports the function that retrieves staff records

# Calculates general statistics using the registered staff members
def calculate_statistics(members):

    total_staff = len(members)

    # Sets store unique values and automatically prevent duplicates
    departments = set()
    buildings = set()
    positions = set()

    for member in members:

        # lower() prevents differences in capitalization from creating duplicates
        departments.add(member.department.lower())
        buildings.add(member.building.lower())
        positions.add(member.position.lower())

    total_departments = len(departments)
    total_buildings = len(buildings)
    total_positions = len(positions)

    average_department = 0
    average_building = 0

    # Prevents division by zero when there are no registered departments
    if total_departments > 0:
        average_department = total_staff / total_departments

    # Prevents division by zero when there are no registered buildings
    if total_buildings > 0:
        average_building = total_staff / total_buildings

    # A dictionary stores each statistic with a descriptive key
    statistics = {
        "total_staff": total_staff,
        "total_departments": total_departments,
        "total_buildings": total_buildings,
        "total_positions": total_positions,
        "average_department": average_department,
        "average_building": average_building
    }

    return statistics


# Retrieves staff records and displays the calculated statistics
def display_statistics():

    print("\n" + "=" * 50)
    print("STAFF STATISTICS".center(50))
    print("=" * 50)

    members = get_all_staff()

    # None indicates that an error occurred while retrieving the records
    if members is None:
        return

    if len(members) == 0:
        print("No staff members registered.")
        return

    statistics = calculate_statistics(members)

    # Dictionary values are accessed using their corresponding keys
    # The <35 format aligns each label to the left within 35 characters
    print(f"{'Total staff members:':<35}{statistics['total_staff']}")
    print(f"{'Total departments:':<35}{statistics['total_departments']}")
    print(f"{'Total buildings:':<35}{statistics['total_buildings']}")
    print(f"{'Total positions:':<35}{statistics['total_positions']}")

    print("-" * 50)

    # .2f displays decimal numbers with two digits after the decimal point
    print(f"{'Average staff per department:':<35}{statistics['average_department']:.2f}")
    print(f"{'Average staff per building:':<35}{statistics['average_building']:.2f}")

    print("=" * 50)
