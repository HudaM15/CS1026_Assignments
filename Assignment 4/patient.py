# Name: Huda Mohiuddin
# Date: Friday, April 3, 2026
# Description: Defines the Patient class, storing patient info, medical conditions,
#              and associated workout sessions, with methods to analyze health
#              trends and playlists.

from workout import Workout


class Patient:
    """
    Function: Initializes a Patient object with identifying information.
    Parameters:
        patient_id (str): The unique identifier for the patient.
        name (str): The patient's name.
        age (int): The patient's age.
        conditions (iterable): A collection of medical conditions.
    Returns: None
    """
    def __init__(self, patient_id, name, age, conditions):
        self._patient_id = patient_id
        self._name = name
        self._age = age
        self._conditions = set(conditions)
        self._sessions = {}

    """
    Function: Get the patient ID
    Parameters: None
    Returns:
        str: Patient ID
    """
    def get_patient_id(self):
        return self._patient_id

    """
    Function: Get the patient's name
    Parameters: None
    Returns:
        str: Patient name
    """
    def get_name(self):
        return self._name

    """
    Function: Get the patient's age
    Parameters: None
    Returns:
        int: Patient age
    """
    def get_age(self):
        return self._age

    """
    Function: Get a copy of the patient's conditions
    Parameters: None
    Returns:
        set: Set of condition strings
    """
    def get_conditions(self):
        return self._conditions.copy()

    """
    Function: Get a copy of the patient's sessions
    Parameters: None
    Returns:
        dict: Mapping of session IDs to Workout objects
    """
    def get_sessions(self):
        return self._sessions.copy()

    """
    Function: Update the patient's name
    Parameters:
        name (str): New name
    Returns: None
    """
    def set_name(self, name):
        self._name = name

    """
    Function: Update the patient's age with validation
    Parameters:
        age (int): New age
    Returns: None
    """
    def set_age(self, age):
        if not isinstance(age, int) or age <= 0:
            raise ValueError("Age must be a positive integer.")
        self._age = age

    """
    Function: Add a medical condition
    Parameters:
        condition (str): Condition to add
    Returns: None
    """
    def add_condition(self, condition):
        self._conditions.add(condition)

    """
    Function: Remove a medical condition if it exists
    Parameters:
        condition (str): Condition to remove
    Returns: None
    """
    def remove_condition(self, condition):
        self._conditions.discard(condition)

    """
    Function: Add a workout session
    Parameters:
        session (Workout): Session to add
    Returns: None
    """
    def add_session(self, session):
        if not isinstance(session, Workout):
            raise ValueError("Expected a Workout object.")
        self._sessions[session.get_session_id()] = session

    """
    Function: Retrieve a session by ID
    Parameters:
        session_id (str): Session ID
    Returns:
        Workout or None: Matching session or None if not found
    """
    def get_session(self, session_id):
        return self._sessions.get(session_id)

    """
    Function: Calculate overall average heart rate across all sessions
    Parameters: None
    Returns:
        float or None: Average heart rate, or None if no data
    """
    def get_overall_avg_heart_rate(self):
        readings = []
        # Collect all Vitals readings
        for s in self._sessions.values():
            readings.extend(s.get_log())
        if not readings:
            return None
        # Compute average heart rate across all readings
        return sum(vital.get_heart_rate() for vital in readings) / len(readings)

    """
    Function: Get heart rate trend over time
    Parameters: None
    Returns:
        list: List of tuples (date, average heart rate) sorted by date
    """
    def get_heart_rate_trend(self):
        trend = []
        for s in self._sessions.values():
            avg = s.get_average_heart_rate()
            if avg is not None:
                trend.append((s.get_date(), avg))
        # Sorted by date
        return sorted(trend)

    """
    Function: Identify the session with the most abnormal readings
    Parameters: None
    Returns:
        Workout or None: Session with most abnormal readings
    """
    def get_worst_session(self):
        if not self._sessions:
            return None

        worst = None
        max_abnormal = -1

        for s in self._sessions.values():
            count = len(s.get_abnormal_readings())
            if count > max_abnormal:
                max_abnormal = count
                worst = s

        return worst

    """
    Function: Determine the most frequently played genre
    Parameters: None
    Returns:
        str or None: Most common genre, or None if no data
    """
    def get_top_genre(self):
        freq = {}
        for s in self._sessions.values():
            for song in s.get_playlist():
                genre = song.get_genre()
                # Track frequency of each genre
                freq[genre] = freq.get(genre, 0) + 1

        if not freq:
            return None

        # Most frequently played genre
        return max(freq, key=freq.get)

    """
    Function: Return a readable summary of the patient
    Parameters: None
    Returns:
        str: Formatted patient information
    """
    def __str__(self):
        cond = ", ".join(sorted(self._conditions))
        return f"{self._name} ({self._patient_id}) | Age: {self._age} | Conditions: {cond}"

    """
    Function: Return a string representation that can recreate the object
    Parameters: None
    Returns:
        str: String used to recreate the Patient object
    """
    def __repr__(self):
        return f"Patient('{self._patient_id}', '{self._name}', {self._age}, {self._conditions})"

    """
    Function: Compare two Patient objects by patient ID
    Parameters:
        other (Patient): Another Patient object
    Returns:
        bool: True if IDs match, False otherwise
    """
    def __eq__(self, other):
        return isinstance(other, Patient) and self._patient_id == other._patient_id
