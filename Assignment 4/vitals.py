# Name: Huda Mohiuddin
# Date: Friday, April 3, 2026
# Description: Defines a Vitals class that stores validated health measurements
#              (heart rate, blood pressure, O2 saturation, timestamp) and checks for abnormalities.


class Vitals:
    """
    Function: Initialize a Vitals object with validated measurements
    Parameters:
        heart_rate (int): the heart rate in bpm
        blood_pressure (tuple): (systolic, diastolic) values
        o2_saturation (float): oxygen saturation percentage
        timestamp (str): when the reading was recorded
    Returns: None
    """
    def __init__(self, heart_rate, blood_pressure, o2_saturation, timestamp):
        # unpack systolic and diastolic values
        sys, dia = blood_pressure

        # validate input ranges for all vitals
        if not (1 <= heart_rate <= 300):
            raise ValueError(f"Invalid heart rate: {heart_rate}. Must be between 1 and 300.")
        if not (40 <= sys <= 300):
            raise ValueError(f"Invalid systolic blood pressure: {sys}. Must be between 40 and 300.")
        if not (20 <= dia <= 200):
            raise ValueError(f"Invalid diastolic blood pressure: {dia}. Must be between 20 and 200.")
        if not (50.0 <= o2_saturation <= 100.0):
            raise ValueError(f"Invalid O2 saturation: {o2_saturation}. Must be between 50.0 and 100.0.")

        self._heart_rate = heart_rate
        self._blood_pressure = (sys, dia)
        self._o2_saturation = o2_saturation
        self._timestamp = timestamp

    """
    Function: Get the heart rate
    Parameters: None
    Returns:
        int: the heart rate in bpm
    """
    def get_heart_rate(self):
        return self._heart_rate

    """
    Function: Get the blood pressure
    Parameters: None
    Returns:
        tuple: (systolic, diastolic) values
    """
    def get_blood_pressure(self):
        return self._blood_pressure

    """
    Function: Get the oxygen saturation
    Parameters: None
    Returns:
        float: the oxygen saturation percentage
    """
    def get_o2_saturation(self):
        return self._o2_saturation

    """
    Function: Get the timestamp
    Parameters: None
    Returns:
        str: when the reading was recorded
    """
    def get_timestamp(self):
        return self._timestamp

    """
    Function: Check if any vital is outside normal ranges
    Parameters: None
    Returns:
        bool: True if abnormal, False otherwise
    """
    def is_abnormal(self):
        hr = self._heart_rate
        sys, dia = self._blood_pressure
        o2 = self._o2_saturation

        # check against normal resting ranges
        return (hr < 60 or hr > 100 or
                sys < 90 or sys > 140 or
                dia < 60 or dia > 90 or
                o2 < 95.0)

    """
    Function: Return a readable string of the vitals
    Parameters: None
    Returns:
        str: formatted vital sign summary
    """
    def __str__(self):
        sys, dia = self._blood_pressure
        return f"HR: {self._heart_rate} bpm | BP: {sys}/{dia} | O2: {self._o2_saturation}% | {self._timestamp}"

    """
    Function: Return a string representation of the vitals
    Parameters: None
    Returns:
        str: a string that recreates the Vitals object
    """
    def __repr__(self):
        return f"Vitals({self._heart_rate}, {self._blood_pressure}, {self._o2_saturation}, '{self._timestamp}')"

    """
    Function: Compare two Vitals objects for equality
    Parameters:
        other (Vitals): another Vitals object
    Returns:
        bool: True if all values match, False otherwise
    """
    def __eq__(self, other):
        return isinstance(other, Vitals) and \
               self._heart_rate == other._heart_rate and \
               self._blood_pressure == other._blood_pressure and \
               self._o2_saturation == other._o2_saturation and \
               self._timestamp == other._timestamp

    """
    Function: Check if this heart rate is lower than another
    Parameters:
        other (Vitals): another Vitals object
    Returns:
        bool: True if lower, False otherwise
    """
    def __lt__(self, other):
        return self._heart_rate < other._heart_rate

    """
    Function: Check if this heart rate is higher than another
    Parameters:
        other (Vitals): another Vitals object
    Returns:
        bool: True if higher, False otherwise
    """
    def __gt__(self, other):
        return self._heart_rate > other._heart_rate
