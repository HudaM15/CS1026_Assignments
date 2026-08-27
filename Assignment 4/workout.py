# Name: Huda Mohiuddin
# Date: Friday, April 3, 2026
# Description: Defines a Workout class that stores a playlist of Song objects
#              and a log of Vitals readings, with methods to analyze heart rate
#              and music effects during a session.

from song import Song
from vitals import Vitals


class Workout:
    """
    Function: Initialize a Workout object with session ID and date
    Parameters:
        session_id (str): unique workout identifier
        date (str): date of the session
    Returns: None
    """
    def __init__(self, session_id, date):
        self._session_id = session_id
        self._date = date
        self._playlist = []
        self._log = []

    """
    Function: Get the session ID
    Parameters: None
    Returns:
        str: the workout session ID
    """
    def get_session_id(self):
        return self._session_id

    """
    Function: Get the session date
    Parameters: None
    Returns:
        str: the date of the session
    """
    def get_date(self):
        return self._date

    """
    Function: Get a copy of the playlist
    Parameters: None
    Returns:
        list: list of Song objects
    """
    def get_playlist(self):
        return self._playlist.copy()

    """
    Function: Get a copy of the vitals log
    Parameters: None
    Returns:
        list: list of Vitals objects
    """
    def get_log(self):
        return self._log.copy()

    """
    Function: Add a Song to the playlist
    Parameters:
        song (Song): the song to add
    Returns: None
    """
    def add_song(self, song):
        # validate input type
        if not isinstance(song, Song):
            raise ValueError("Expected a Song object.")
        self._playlist.append(song)

    """
    Function: Add a Vitals reading to the log
    Parameters:
        vitals (Vitals): the vitals reading to add
    Returns: None
    """
    def add_vital(self, vitals):
        # validate input type
        if not isinstance(vitals, Vitals):
            raise ValueError("Expected a Vitals object.")
        self._log.append(vitals)

    """
    Function: Calculate average heart rate for the session
    Parameters: None
    Returns:
        float or None: average bpm, or None if no readings
    """
    def get_average_heart_rate(self):
        if not self._log:
            return None
        # calculate the mean heart rate from all readings
        return sum(vital.get_heart_rate() for vital in self._log) / len(self._log)

    """
    Function: Get unique genres in the playlist
    Parameters: None
    Returns:
        set: unique genre strings
    """
    def get_unique_genres(self):
        # set comprehension ensures unique genres only
        return {s.get_genre() for s in self._playlist}

    """
    Function: Get all abnormal vitals readings
    Parameters: None
    Returns:
        list: Vitals objects that are abnormal
    """
    def get_abnormal_readings(self):
        # filter only the vitals marked abnormal
        return [v for v in self._log if v.is_abnormal()]

    """
    Function: Divide vitals readings into segments per song
    Parameters: None
    Returns:
        list or None: list of (Song, list of Vitals) tuples, or None if insufficient data
    """
    def get_segments(self):
        if not self._playlist or not self._log:
            return None

        segments = []
        n_songs = len(self._playlist)
        n_readings = len(self._log)

        base = n_readings // n_songs  # minimum readings per song
        extra = n_readings % n_songs  # distribute remaining readings

        index = 0
        for i in range(n_songs):
            # assign one extra reading to the first 'extra' songs
            count = base + (1 if i < extra else 0)
            readings = self._log[index:index + count]
            segments.append((self._playlist[i], readings))
            index += count

        return segments

    """
    Function: Identify the song associated with the highest average heart rate
    Parameters: None
    Returns:
        Song or None: the song with the highest average heart rate, or None if unavailable
    """
    def get_peak_heart_rate_song(self):
        segments = self.get_segments()
        if not segments:
            return None

        best_song = None
        best_avg = -1

        for song, readings in segments:
            if readings:
                avg = sum(vital.get_heart_rate() for vital in readings) / len(readings)
                # update if this song has higher avg HR
                if avg > best_avg:
                    best_avg = avg
                    best_song = song

        return best_song

    """
    Function: Return a readable summary of the workout
    Parameters: None
    Returns:
        str: session ID, date, number of songs and readings
    """
    def __str__(self):
        return f"{self._session_id} on {self._date}: {len(self._playlist)} songs, {len(self._log)} readings"

    """
    Function: Return a string representation of the workout
    Parameters: None
    Returns:
        str: string that recreates the Workout object
    """
    def __repr__(self):
        return f"Workout('{self._session_id}', '{self._date}')"

    """
    Function: Compare two Workout objects by session ID
    Parameters:
        other (Workout): another Workout object
    Returns:
        bool: True if session IDs match, False otherwise
    """
    def __eq__(self, other):
        return isinstance(other, Workout) and self._session_id == other._session_id
