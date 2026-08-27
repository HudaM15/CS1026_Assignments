# Name: Huda Mohiuddin
# Date Created: Saturday, March 14, 2026.
# This file runs the room booking program. It loads the room and booking
# data, displays a menu to the user, and performs actions such as
# searching rooms, adding bookings, removing bookings, and saving data.

from booking import *

# Load room and booking data when the program starts
rooms = load_rooms("rooms.csv")
bookings = load_bookings("bookings.tsv")

while True:
    selection = main_menu()
    if selection == 1:
        # Display information about a specific room
        room_number = input("Input room number: ")
        room_number = clean_room_number(room_number)

        # Check if the room exists
        if room_number in rooms:
            print_room_info(rooms, room_number)
        else:
            print("Invalid room number!")

    elif selection == 2:
        # Search for rooms with a specific feature
        feature = input("Input feature to search for: ").lower()
        rooms_with_feature = find_rooms_by_feature(rooms, feature)

        if len(rooms_with_feature) == 0:
            print("No rooms found!")
        else:
            print("Matching rooms:", ", ".join(rooms_with_feature))

    elif selection == 3:
        # Search for rooms with a minimum capacity
        capacity = int(input("Input minimum capacity to search for: "))
        rooms_with_capacity = find_rooms_by_capacity(rooms, capacity)

        if len(rooms_with_capacity) == 0:
            print("No rooms found!")
        else:
            print("Matching rooms:", ", ".join(rooms_with_capacity))

    elif selection == 4:
        # Search for bookings by room and/or date
        room = input("Input room number (or leave empty for all rooms): ")
        date = input("Input date (or leave empty for all dates): ")

        room = clean_room_number(room)
        found_bookings = find_bookings(bookings, room, date)

        if len(found_bookings) == 0:
            print("No bookings found!")
        else:
            # Print each booking dictionary
            for info in found_bookings:
                print("Room:", info["room_number"])
                print("Date:", info["date"])
                print("Hour:", info["hour"])
                print("Attendees:", info["num_attendees"])
                print("Purpose:", info["purpose"])
                print("------------------------------")

    elif selection == 5:
        # Create a new booking
        room = clean_room_number(input("Input room number to book: "))
        date = input("Input date to book: ")
        hour = int(input("Input hour to book: "))
        attendees = int(input("Input number of attendees: "))
        purpose = input("Input purpose of booking: ")

        # Create booking dictionary
        new_booking = {
            "room_number": room,
            "date": date,
            "hour": hour,
            "num_attendees": attendees,
            "purpose": purpose
        }

        # Validate booking before adding it
        if validate_booking(rooms, bookings, new_booking):
            add_booking(bookings, new_booking)
            print("Booked.")
        else:
            print("Booking not made!")

    elif selection == 6:
        # Remove an existing booking
        room = clean_room_number(input("Input room number: "))
        date = input("Input date: ")
        hour = int(input("Input hour: "))

        removed = remove_booking(bookings, room, date, hour)

        if removed:
            print("Booking removed.")
        else:
            print("Booking not found!")

    elif selection == 7:
        # Display underbooked rooms (below 20% capacity)
        percentage = 0.2
        underbooked_rooms = under_booked(rooms, bookings, percentage)

        if len(underbooked_rooms) == 0:
            print("No underbooked rooms.")
        else:
            print("Under booked rooms:")
            print(f"{'Room':<10} {'Date':<12} {'Hour':<6} {'Percent Capacity'}")
            for info in underbooked_rooms:
                print(f"{info[0]:<10} {info[1]:<12} {info[2]:<6} {info[3] * 100:.1f}%")

    elif selection == 8:
        # Save bookings to a new file
        file_name = input("Input file name to save bookings in: ")
        save_bookings(bookings, file_name)
        print("Saved!")

    elif selection == 9:
        # Exit the program
        break
