# Harding Staff Directory Pro
# Database Management

import sqlite3  # Built-in module for working with SQLite databases
from staff import StaffMember  # Imports our custom class

DATABASE_NAME = "staff.db"

def connect_database():
    # Opens the database or creates it if it does not exist
    connection = sqlite3.connect(DATABASE_NAME)
    return connection


# Creates the database table before the main program starts
def initialize_database():
    connection = None  # Initially, no database connection has been established

    try:
        connection = connect_database()
        cursor = connection.cursor()

        # Creates the staff table only if it does not already exist
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS staff (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                position TEXT NOT NULL,
                building TEXT NOT NULL,
                room TEXT NOT NULL,
                phone TEXT NOT NULL,
                department TEXT NOT NULL
            )
        """)

        connection.commit()  # Saves the database changes

        print("Database initialized successfully.")
        return True

    except sqlite3.Error as error:
        print(f"Database error: {error}")
        return False

    finally:
        # Closes the connection only if it was successfully established
        if connection is not None:
            connection.close()


def insert_staff(member):
    connection = None

    try:
        connection = connect_database()
        cursor = connection.cursor()

        # The first argument contains the SQL statement
        # The second argument provides the tuple of values for the ? placeholders
        # The placeholders (?) safely receive the values from the tuple
        cursor.execute("""
            INSERT INTO staff
            (name, position, building, room, phone, department)
            VALUES (?, ?, ?, ?, ?, ?)
        """, member.to_tuple())

        connection.commit()
        return True

    except sqlite3.Error as error:
        print(f"Error adding staff member: {error}")
        return False

    finally:
        if connection is not None:
            connection.close()


def get_all_staff():
    connection = None

    try:
        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT name, position, building, room, phone, department, id
            FROM staff
            ORDER BY name
        """)

        rows = cursor.fetchall()  # Retrieves all records from the query

        members = []

        for row in rows:
            # Converts each database record into a StaffMember object
            # The last value, row[6], contains the unique database ID
            member = StaffMember(row[0], row[1], row[2],
                                row[3], row[4], row[5], row[6])

            members.append(member)

        return members

    except sqlite3.Error as error:
        print(f"Error retrieving staff members: {error}")
        return None

    finally:
        if connection is not None:
            connection.close()


def search_staff(field, keyword):
    connection = None

    # Restricts searches to valid database columns
    valid_fields = ["name", "building", "department", "position"]

    if field not in valid_fields:
        print("Invalid search field.")
        return None

    try:
        connection = connect_database()
        cursor = connection.cursor()
      
        # LIKE searches for partial matches
        # LOWER converts both values to lowercase
        cursor.execute(f"""
            SELECT name, position, building, room, phone, department, id
            FROM staff
            WHERE LOWER({field}) LIKE LOWER(?)
            ORDER BY name
        """, ("%" + keyword + "%",)) # The % wildcards allow characters before and after the keyword (contains the keyword anywhere)
                                     # The trailing comma creates a single-element tuple for the SQL placeholder

        rows = cursor.fetchall()

        members = []

        for row in rows:
            # Converts each database record into a StaffMember object
            # The last value, row[6], contains the unique database ID
            member = StaffMember(row[0], row[1], row[2],
                                row[3], row[4], row[5], row[6])
           
            members.append(member)

        return members

    except sqlite3.Error as error:
        print(f"Error searching staff members: {error}")
        return None

    finally:
        if connection is not None:
            connection.close()


# Retrieves a single staff member using their unique ID
def get_staff_by_id(staff_id):
    connection = None

    try:
        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT name, position, building, room, phone, department, id
            FROM staff
            WHERE id = ?
        """, (staff_id,))

        row = cursor.fetchone()  # Retrieves only one matching record

        # Returns None if the ID does not exist
        if row is None:
            return None

        return StaffMember(row[0], row[1], row[2],
                           row[3], row[4], row[5], row[6])

    except sqlite3.Error as error:
        print(f"Error retrieving staff member: {error}")
        return None

    finally:
        if connection is not None:
            connection.close()


# Updates an existing staff record using its unique ID
def update_staff_record(member):
    connection = None

    try:
        connection = connect_database()
        cursor = connection.cursor()

        # Combines the six staff attributes with the staff ID
        values = member.to_tuple() + (member.staff_id,)

        cursor.execute("""
            UPDATE staff
            SET name = ?,
                position = ?,
                building = ?,
                room = ?,
                phone = ?,
                department = ?
            WHERE id = ?
        """, values)

        connection.commit()

        # Returns True if at least one record was affected
        return cursor.rowcount > 0

    except sqlite3.Error as error:
        print(f"Error updating staff member: {error}")
        return False

    finally:
        if connection is not None:
            connection.close()


# Deletes a staff member using their unique ID
def delete_staff_record(staff_id):
    connection = None

    try:
        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM staff
            WHERE id = ?
        """, (staff_id,))

        connection.commit()

        # Checks whether a record was actually deleted
        return cursor.rowcount > 0

    except sqlite3.Error as error:
        print(f"Error deleting staff member: {error}")
        return False

    finally:
        if connection is not None:
            connection.close()
