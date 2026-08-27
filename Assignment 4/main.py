# Name: Huda Mohiuddin
# Date: Friday, April 3, 2026
# Description: Main program to interact with the clinic system via a text-based
#              menu, allowing users to manage patients, sessions, songs, vitals,
#              and export reports.

from clinic import Clinic
from song import Song
from vitals import Vitals
from workout import Workout
from patient import Patient

"""
Function: Displays the menu and gets a valid selection from the user.
Parameters: None
Returns (int): A number between 1 and 14 representing the user's choice.
"""


def get_menu_selection():
    print("\nSelect an option:")
    # Display menu
    print(" 1) Import patients from a CSV file")
    print(" 2) Add a new patient")
    print(" 3) Add a workout session to a patient")
    print(" 4) Add a song to a session playlist")
    print(" 5) Log a vital reading for a session")
    print(" 6) View all patients")
    print(" 7) View sessions for a patient")
    print(" 8) View abnormal readings for a session")
    print(" 9) View a patient heart rate trend")
    print("10) View all conditions in the clinic")
    print("11) View patients with all of a set of conditions")
    print("12) View clinic-wide genre heart rate averages")
    print("13) Export patient report to .txt file")
    print("14) Quit")

    # Keep asking until the user enters a valid number
    while True:
        selection = input("\nInput selection (1-14): ").strip()
        if selection.isdigit() and 1 <= int(selection) <= 14:
            return int(selection)
        else:
            print("Invalid input. Try again.")


# Create the clinic object
clinic = Clinic("FitTrack Clinic")

# Main program loop
while True:
    selection = get_menu_selection()

    # Option 1: Load patients from CSV file
    if selection == 1:
        file_name = input("Enter filename: ").strip()
        try:
            clinic.load_csv(file_name)
            print(f"Patients loaded from {file_name}.")
        except FileNotFoundError:
            print(f"Error: File not found: {file_name}")

    # Option 2: Add a new patient
    elif selection == 2:
        try:
            patient_id = input("Enter patient ID: ").strip()
            name = input("Enter patient name: ").strip()
            age = int(input("Enter patient age: ").strip())
            conditions_input = input("Enter conditions (comma-separated, or leave blank): ").strip()
            conditions = set()
            if conditions_input:
                # Split input by commas and clean whitespace
                for c in conditions_input.split(","):
                    if c.strip():
                        conditions.add(c.strip())

            # Create Patient object and add to clinic
            patient_info = Patient(patient_id, name, age, conditions)
            clinic.add_patient(patient_info)
            print(f"Patient added: {patient_info}")
        except ValueError as e:
            print(f"Error: {e}")

    # Option 3: Add a workout session
    elif selection == 3:
        try:
            patient_id = input("Enter patient ID: ").strip()
            session_id = input("Enter session ID: ").strip()
            date = input("Enter session date (YYYY-MM-DD): ").strip()

            patient = clinic.get_patient(patient_id)
            session = Workout(session_id, date)
            patient.add_session(session)

            print(f"Session added: {session}")
        except ValueError as e:
            print(f"Error: {e}")

    # Option 4: Add a song to a session
    elif selection == 4:
        try:
            patient_id = input("Enter patient ID: ").strip()
            session_id = input("Enter session ID: ").strip()
            title = input("Enter song title: ").strip()
            artist = input("Enter artist name: ").strip()
            bpm = int(input("Enter BPM: ").strip())
            genre = input("Enter genre: ").strip()

            patient = clinic.get_patient(patient_id)
            session = patient.get_session(session_id)

            if session is None:
                print("Error: Session not found.")
            else:
                # Create Song object and add to session
                song = Song(title, artist, bpm, genre)
                session.add_song(song)
                print(f"Song added: {song}")
        except ValueError as e:
            print(f"Error: {e}")

    # Option 5: Add a vital reading
    elif selection == 5:
        try:
            patient_id = input("Enter patient ID: ").strip()
            session_id = input("Enter session ID: ").strip()
            heart_rate = int(input("Enter heart rate: ").strip())
            systolic = int(input("Enter systolic BP: ").strip())
            diastolic = int(input("Enter diastolic BP: ").strip())
            o2 = float(input("Enter O2 saturation: ").strip())
            timestamp = input("Enter timestamp (YYYY-MM-DD HH:MM): ").strip()

            patient = clinic.get_patient(patient_id)
            session = patient.get_session(session_id)

            if session is None:
                print("Error: Session not found.")
            else:
                # Create and add vital reading
                vitals_info = Vitals(heart_rate, (systolic, diastolic), o2, timestamp)
                session.add_vital(vitals_info)
                print("Vital reading added.")
        except ValueError as e:
            print(f"Error: {e}\nVital reading not added.")

    # Option 6: View all patients
    elif selection == 6:
        patients = clinic.get_patients()
        if not patients:
            print("No patients in the clinic.")
        else:
            for p in patients.values():
                print(p)

    # Option 7: View sessions for a patient
    elif selection == 7:
        try:
            patient_id = input("Enter patient ID: ").strip()

            patient = clinic.get_patient(patient_id)
            sessions = patient.get_sessions()

            if not sessions:
                print("No sessions found.")
            else:
                for s in sessions.values():
                    print(s)
        except ValueError as e:
            print(f"Error: {e}")

    # Option 8: View abnormal readings
    elif selection == 8:
        try:
            patient_id = input("Enter patient ID: ").strip()
            session_id = input("Enter session ID: ").strip()

            patient = clinic.get_patient(patient_id)
            session = patient.get_session(session_id)

            if session is None:
                print("Error: Session not found.")
            else:
                abnormal = session.get_abnormal_readings()
                if not abnormal:
                    print("No abnormal readings in this session.")
                else:
                    for v in abnormal:
                        print(v)
        except ValueError as e:
            print(f"Error: {e}")

    # Option 9: View heart rate trend
    elif selection == 9:
        try:
            patient_id = input("Enter patient ID: ").strip()

            patient = clinic.get_patient(patient_id)
            trend = patient.get_heart_rate_trend()

            if not trend:
                print(f"No readings available for {patient.get_name()}.")
            else:
                for date, avg in trend:
                    print(f"{date}: {round(avg, 1)} bpm")
        except ValueError as e:
            print(f"Error: {e}")

    # Option 10: View all conditions
    elif selection == 10:
        conditions = clinic.get_all_conditions()
        if not conditions:
            print("No conditions recorded in the clinic.")
        else:
            print(f"All conditions in the clinic: {conditions}")

    # Option 11: Find patients with certain conditions
    elif selection == 11:
        conditions_input = input("Enter conditions separated by commas: ").strip()
        conditions = set(c.strip() for c in conditions_input.split(",") if c.strip())

        result = clinic.get_patients_with_conditions(conditions)
        print(f"Patients with all of {conditions}: {result}")

    # Option 12: View genre averages
    elif selection == 12:
        averages = clinic.get_genre_hr_averages()
        if not averages:
            print("No genre data available.")
        else:
            print("Clinic-wide genre heart rate averages:")
            for g, avg in sorted(averages.items()):
                print(f"  {g}: {round(avg, 1)} bpm")

    # Option 13: Export report
    elif selection == 13:
        try:
            patient_id = input("Enter patient ID: ").strip()
            file_name = f"report_{patient_id}.txt"
            clinic.export_patient_report(patient_id, file_name)
            print(f"Report exported to {file_name}.")
        except ValueError as e:
            print(f"Error: {e}")

    # Option 14: Quit program
    elif selection == 14:
        print("Goodbye!")
        break
