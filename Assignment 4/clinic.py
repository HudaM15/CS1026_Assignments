# Name: Huda Mohiuddin
# Date: Friday, April 3, 2026
# Description: Defines the Clinic class to manage multiple Patient objects,
#              providing methods for adding patients, searching, CSV import,
#              and clinic-wide analysis.

import csv
from patient import Patient
from workout import Workout
from song import Song
from vitals import Vitals


class Clinic:
    """
    Function: Initialize a Clinic object
    Parameters:
        name (str): Clinic name
    Returns: None
    """
    def __init__(self, name):
        self._name = name
        self._patients = {}

    """
    Function: Get the clinic name
    Parameters: None
    Returns:
        str: Clinic name
    """
    def get_name(self):
        return self._name

    """
    Function: Update the clinic name
    Parameters:
        name (str): New clinic name
    Returns: None
    """
    def set_name(self, name):
        self._name = name

    """
    Function: Get a copy of all patients
    Parameters: None
    Returns:
        dict: Mapping of patient IDs to Patient objects
    """
    def get_patients(self):
        return self._patients.copy()

    """
    Function: Add a patient to the clinic
    Parameters:
        patient (Patient): Patient to add
    Returns: None
    """
    def add_patient(self, patient):
        self._patients[patient.get_patient_id()] = patient

    """
    Function: Retrieve a patient by ID
    Parameters:
        patient_id (str): Patient ID
    Returns:
        Patient: Matching patient
    Raises:
        ValueError: If patient not found
    """
    def get_patient(self, patient_id):
        if patient_id not in self._patients:
            raise ValueError(f"Patient not found: {patient_id}")
        return self._patients[patient_id]

    """
    Function: Search patients by name (case-insensitive)
    Parameters:
        name (str): Name or partial name
    Returns:
        list: Matching Patient objects
    """
    def search_patients_by_name(self, name):
        name = name.lower()
        return [p for p in self._patients.values()
                if name in p.get_name().lower()]

    """
    Function: Find patients with a specific condition
    Parameters:
        condition (str): Condition to search
    Returns:
        set: Patient IDs with the condition
    """
    def get_patients_with_condition(self, condition):
        result = set()
        for p in self._patients.values():
            if condition in p.get_conditions():
                result.add(p.get_patient_id())
        return result

    """
    Function: Get all conditions across the clinic
    Parameters: None
    Returns:
        set: All unique conditions
    """
    def get_all_conditions(self):
        all_conditions = set()
        for p in self._patients.values():
            # Union of all patients' conditions
            all_conditions |= p.get_conditions()
        return all_conditions

    """
    Function: Find patients with all given conditions
    Parameters:
        conditions (iterable): Conditions to check
    Returns:
        set: Patient IDs meeting criteria
    """
    def get_patients_with_conditions(self, conditions):
        conditions = set(conditions)
        result = set()

        for p in self._patients.values():
            # Must have all given conditions
            if p.get_conditions().issuperset(conditions):
                result.add(p.get_patient_id())

        return result

    """
    Function: Find patient with highest average heart rate
    Parameters: None
    Returns:
        Patient or None: Patient with highest average HR
    """
    def get_highest_avg_hr_patient(self):
        best_patient = None
        best_avg = -1

        for p in self._patients.values():
            avg = p.get_overall_avg_heart_rate()
            if avg is not None and avg > best_avg:
                best_avg = avg
                best_patient = p

        return best_patient

    """
    Function: Calculate average heart rate by genre
    Parameters: None
    Returns:
        dict: Mapping of genre to average heart rate
    """
    def get_genre_hr_averages(self):
        totals = {}
        counts = {}

        for p in self._patients.values():
            for s in p.get_sessions().values():
                segments = s.get_segments()
                # Skip sessions without segment data
                if segments is None:
                    continue

                for song, readings in segments:
                    # Skip songs with no readings
                    if not readings:
                        continue

                    avg = sum(vital.get_heart_rate() for vital in readings) / len(readings)
                    genre = song.get_genre()

                    totals[genre] = totals.get(genre, 0) + avg
                    counts[genre] = counts.get(genre, 0) + 1

        result = {}
        # Compute average per genre
        for g in totals:
            result[g] = totals[g] / counts[g]

        return result

    """
    Function: Load clinic data from a CSV file
    Parameters:
        file_name (str): Name of the CSV file
    Returns: None
    """
    def load_csv(self, file_name):
        # Open the CSV file with utf-8 encoding
        with open(file_name, newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)

            # Process each row depending on the record type
            for row in reader:
                record_type = row["record_type"].strip()

                if record_type == "patient":
                    # Extract patient information
                    patient_id = row["patient_id"].strip()
                    patient_name = row["name"].strip()
                    patient_age = int(row["age"].strip())

                    # Parse and clean conditions, separated by '|'
                    patient_conditions = set()
                    for condition in row["conditions"].split("|"):
                        if condition.strip():
                            patient_conditions.add(condition.strip())

                    # Create and add Patient object to clinic
                    self.add_patient(Patient(patient_id, patient_name, patient_age, patient_conditions))

                elif record_type == "session":
                    # Link a new Workout session to the corresponding patient
                    patient = self.get_patient(row["patient_id"].strip())
                    session = Workout(row["session_id"].strip(), row["date"].strip())
                    patient.add_session(session)

                elif record_type == "song":
                    # Add a Song to the specified session's playlist
                    patient = self.get_patient(row["patient_id"].strip())
                    session = patient.get_session(row["session_id"].strip())

                    if session:
                        song = Song(
                            row["title"].strip(),
                            row["artist"].strip(),
                            int(row["bpm"].strip()),
                            row["genre"].strip()
                        )
                        session.add_song(song)

                elif record_type == "vital":
                    patient_id = row["patient_id"].strip()
                    session_id = row["session_id"].strip()

                    try:
                        vital_reading = Vitals(
                            int(row["heart_rate"].strip()),
                            (
                                int(row["bp_systolic"].strip()),
                                int(row["bp_diastolic"].strip())
                            ),
                            float(row["o2_saturation"].strip()),
                            row["timestamp"].strip()
                        )

                        # Attach vital reading to the correct patient session
                        self.get_patient(patient_id).get_session(session_id).add_vital(vital_reading)

                    except ValueError as e:
                        # Skip and report invalid vital readings
                        print(f"Skipping invalid vital reading for "
                              f"{patient_id} ({session_id}, {row['timestamp']}): {e}")

    """
    Function: Export a patient report to a text file
    Parameters:
        patient_id (str): Patient ID
        file_name (str): Output file name
    Returns: None
    """
    def export_patient_report(self, patient_id, file_name):
        # Retrieve the Patient object by ID
        patient = self.get_patient(patient_id)

        # Open the file for writing in UTF-8 encoding
        with open(file_name, "w", encoding="utf-8") as report_file:
            # Write header
            report_file.write("=" * 60 + "\n")
            report_file.write("FITTRACK CLINIC — PATIENT REPORT\n")
            report_file.write("=" * 60 + "\n")

            # Write patient basic information
            report_file.write(f"Patient: {patient.get_name()}\n")
            report_file.write(f"ID: {patient.get_patient_id()}\n")
            report_file.write(f"Age: {patient.get_age()}\n")

            # Write patient conditions, sorted alphabetically
            conditions_str = ", ".join(sorted(patient.get_conditions()))
            report_file.write(f"Conditions: {conditions_str}\n")
            report_file.write("-" * 60 + "\n\n")

            # Loop through each workout session
            for session in patient.get_sessions().values():
                report_file.write(f"SESSION: {session.get_session_id()}  |  Date: {session.get_date()}\n")
                report_file.write("  Playlist:\n")

                # List songs in the session's playlist
                for index, song in enumerate(session.get_playlist(), 1):
                    report_file.write(f"    {index}. {song}\n")

                # List unique genres for this session
                genres_str = ", ".join(sorted(session.get_unique_genres()))
                report_file.write(f"  Genres this session: {genres_str}\n")

                # Write average heart rate for the session
                avg_heart_rate = session.get_average_heart_rate()
                if avg_heart_rate is not None:
                    report_file.write(f"  Average heart rate: {round(avg_heart_rate, 1)} bpm\n")
                else:
                    report_file.write("  Average heart rate: N/A\n")

                # Write abnormal readings if any
                abnormal_readings = session.get_abnormal_readings()
                if not abnormal_readings:
                    report_file.write("  Abnormal readings: none\n")
                else:
                    report_file.write("  Abnormal readings:\n")
                    for vital in abnormal_readings:
                        report_file.write(f"    {vital}\n")

                report_file.write("\n")

            # Write summary section
            report_file.write("-" * 60 + "\n")
            report_file.write("SUMMARY\n")
            report_file.write("-" * 60 + "\n")

            # Overall average heart rate across all sessions
            overall_avg = patient.get_overall_avg_heart_rate()
            if overall_avg is not None:
                report_file.write(f"Overall average heart rate: {round(overall_avg, 1)} bpm\n")
            else:
                report_file.write("Overall average heart rate: N/A\n")

            # Most frequently played genre across all sessions
            report_file.write(f"Most frequent genre: {patient.get_top_genre()}\n")

            # Worst session based on abnormal readings
            worst_session = patient.get_worst_session()
            if worst_session:
                report_file.write(f"Worst session (most abnormal readings): {worst_session.get_session_id()}\n")

            # Heart rate trend across sessions
            report_file.write("\nHeart rate trend (oldest to newest):\n")
            for date, avg in patient.get_heart_rate_trend():
                report_file.write(f"  {date}: {round(avg, 1)} bpm\n")

            # Footer line
            report_file.write("=" * 60 + "\n")

    """
    Function: Return a readable summary of the clinic
    Parameters: None
    Returns:
        str: Clinic name and number of patients
    """
    def __str__(self):
        return f"{self._name} | {len(self._patients)} patients"

    """
    Function: Return a string representation that can recreate the object
    Parameters: None
    Returns:
        str: String used to recreate the Clinic object
    """
    def __repr__(self):
        return f"Clinic('{self._name}')"

    """
    Function: Compare two Clinic objects by name
    Parameters:
        other (Clinic): Another Clinic object
    Returns:
        bool: True if names match, False otherwise
    """
    def __eq__(self, other):
        return isinstance(other, Clinic) and self._name == other._name
