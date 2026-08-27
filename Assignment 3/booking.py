# Name: Huda Mohiuddin
# Date Created: Saturday, March 14, 2026.
# This file contains all functions used for the room booking system.
# These functions handle tasks such as loading room data, loading booking
# data, searching rooms, validating bookings, adding/removing bookings,
# and saving booking information to a file.


def clean_room_number(room_number):
    """
    This functions cleans a room number string.

    Parameters:
    room_number (str): A room number that may contain spaces,
                       punctuation, or mixed case.

    Returns:
    cleaned_string (str): A cleaned room number containing only
                          uppercase alphanumeric characters.
    """
    cleaned_string = ""
    for character in room_number:
        if character.isalnum():
            cleaned_string += character.upper()
    return cleaned_string


def load_rooms(file_name):
    """
    This function loads room information from a CSV file.

    Parameters:
    file_name (str): Name of the CSV file containing room data.

    Returns:
    rooms_info (dict): A dictionary where the keys are cleaned
                       room numbers and the values are
                       dictionaries containing building, capacity,
                       and features for each room.
    """
    rooms_info = {}

    # Open the file and read all lines
    with open(file_name, "r") as file:
        lines = file.readlines()

    # Skip the header row and process the rest
    for line in lines[1:]:
        parts = line.strip().split(",")

        # Extract room information
        room_number = clean_room_number(parts[0])
        building = parts[1]
        capacity = int(parts[2])
        features = parts[3].split("|")

        # Store room details in dictionary
        rooms_info[room_number] = {
            "building": building,
            "capacity": capacity,
            "features": features
        }

    return rooms_info


def load_bookings(file_name):
    """
    This function loads booking information from a TSV file.

    Parameters:
    file_name (str): Name of the TSV file containing booking data.

    Returns:
    bookings (list): A list of dictionaries where each dictionary
                     represents a room booking.
    """
    bookings = []

    # Open the TSV file and read all lines
    with open(file_name, "r") as file:
        lines = file.readlines()

    # Skip header and process booking rows
    for line in lines[1:]:
        parts = line.strip().split("\t")

        # Create a booking dictionary
        booking = {
            "room_number": clean_room_number(parts[0]),
            "date": parts[1],
            "hour": int(parts[2]),
            "num_attendees": int(parts[3]),
            "purpose": parts[4]
        }

        bookings.append(booking)

    return bookings


def print_room_info(room_dict, room_number):
    """
    This function prints formatted information about a room.

    Parameters:
    room_dict (dict): Dictionary containing room information.
    room_number (str): Clean room number to display.

    Returns: None
    """
    room_info = room_dict[room_number]

    print("Room:", room_number)
    print("Building:", room_info["building"])
    print("Capacity:", room_info["capacity"])
    print("Features:")

    for feature in room_info["features"]:
        print(f"\t{feature}")


def find_rooms_by_feature(room_dict, feature_tag):
    """
    This function finds all rooms containing a specific feature.

    Parameters:
    room_dict (dict): Dictionary of room data.
    feature_tag (str): Feature to search for.

    Returns:
    rooms_by_feature (list): List of room numbers that contain
                             the feature.
    """
    rooms_by_feature = []

    for room in room_dict:
        if feature_tag in room_dict[room]["features"]:
            rooms_by_feature.append(room)

    return rooms_by_feature


def find_rooms_by_capacity(room_dict, min_capacity):
    """
    This function finds rooms that can hold at least a certain number of people.

    Parameters:
    room_dict (dict): Dictionary of room data.
    min_capacity (int): Minimum required capacity.

    Returns:
    rooms_by_capacity (list): List of room numbers with capacity
                              greater than or equal to min_capacity.
    """
    rooms_by_capacity = []

    for room in room_dict:
        if room_dict[room]["capacity"] >= min_capacity:
            rooms_by_capacity.append(room)

    return rooms_by_capacity


def find_bookings(bookings_list, room_number="", date=""):
    """
    This function filters bookings by room number and/or date.

    Parameters:
    bookings_list (list): List of booking dictionaries.
    room_number (str): Optional room number filter.
    date (str): Optional date filter.

    Returns:
    found_bookings (list): Filtered list of bookings.
    """
    found_bookings = []

    for booking in bookings_list:
        room_match = (room_number == "" or booking["room_number"] == room_number)
        date_match = (date == "" or booking["date"] == date)

        if room_match and date_match:
            found_bookings.append(booking)

    return found_bookings


def remove_booking(bookings_list, room_number, date, hour):
    """
    This function removes a booking that matches room, date, and hour.

    Parameters:
    bookings_list (list): List of booking dictionaries.
    room_number (str): Room number.
    date (str): Booking date.
    hour (int): Booking hour.

    Returns:
    bool: True if booking was removed, False otherwise.
    """
    for booking in bookings_list:
        if (booking["room_number"] == room_number and
                booking["date"] == date and
                booking["hour"] == hour):
            bookings_list.remove(booking)
            return True

    return False


def add_booking(bookings_list, booking):
    """
    This function adds a booking to the bookings list.

    Parameters:
    bookings_list (list): List of booking dictionaries.
    booking (dict): Booking dictionary to add.

    Returns: None
    """
    bookings_list.append(booking)


def validate_booking(room_dict, bookings_list, new_booking):
    """
    This function checks if a new booking is valid.

    Parameters:
    room_dict (dict): Dictionary of room information.
    bookings_list (list): List of existing bookings.
    new_booking (dict): Booking to validate.

    Returns:
    bool: True if booking is valid, False otherwise.
    """
    room = new_booking["room_number"]
    date = new_booking["date"]
    hour = new_booking["hour"]
    attendees = new_booking["num_attendees"]

    # Check if the room exists
    if room not in room_dict:
        print("Invalid room!")
        return False

    # Check date format YYYY-MM-DD
    if len(date) != 10 or date[4] != "-" or date[7] != "-":
        print("Invalid date!")
        return False

    # Check if the room is already booked at the same time
    for booking in bookings_list:
        if (booking["room_number"] == room and
                booking["date"] == date and
                booking["hour"] == hour):
            print("Room already booked at this date and time!")
            return False

    # Check if room capacity can handle attendees
    if attendees > room_dict[room]["capacity"]:
        print("Room does not have required capacity!")
        return False

    return True


def under_booked(room_dict, bookings_list, percentage):
    """
    This function finds bookings where attendance is below a percentage
    of the room's capacity.

    Parameters:
    room_dict (dict): Dictionary of room data.
    bookings_list (list): List of bookings.
    percentage (float): Threshold percentage (0 to 1).

    Returns:
    under_booked_list (list): List of tuples containing underbooked bookings.
    """
    under_booked_list = []

    for booking in bookings_list:
        room = booking["room_number"]
        capacity = room_dict[room]["capacity"]

        # Calculate percentage of room capacity used
        percent_used = booking["num_attendees"] / capacity

        if percent_used < percentage:
            booking_tuple = (room, booking["date"], booking["hour"], percent_used)
            under_booked_list.append(booking_tuple)

    return under_booked_list


def save_bookings(bookings_list, file_name):
    """
    This function saves bookings to a TSV file.

    Parameters:
    bookings_list (list): List of booking dictionaries.
    file_name (str): Name of file to save bookings to.

    Returns: None
    """
    with open(file_name, "w") as file:
        # Write header row
        file.write("room_number\tdate\thour\tnum_attendees\tpurpose\n")

        # Write each booking to file
        for booking in bookings_list:
            line = (
                booking["room_number"] + "\t" +
                booking["date"] + "\t" +
                str(booking["hour"]) + "\t" +
                str(booking["num_attendees"]) + "\t" +
                booking["purpose"] + "\n"
            )

            file.write(line)


def main_menu():
    """
    This function displays the main menu and prompts the user to select an option.

    Returns:
    selection (int): The number corresponding to the chosen menu option (1-9).
    """
    # Display menu options
    print("\nSelect an option:")
    print("1) Display room information.")
    print("2) Search for room by feature.")
    print("3) Search for room by capacity.")
    print("4) Search for booking.")
    print("5) Make booking.")
    print("6) Remove booking.")
    print("7) Find under booked rooms.")
    print("8) Save bookings.")
    print("9) Exit.")

    # Loop until the user enters a valid option
    while True:
        selection = input("\nInput selection (1-9): ")
        if selection.isdigit() and 1 <= int(selection) <= 9:
            break
        else:
            print("Invalid input! Try again.")

    # Return the validated menu selection as an integer
    return int(selection)
