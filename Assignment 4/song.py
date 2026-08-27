# Name: Huda Mohiuddin
# Date: Friday, April 3, 2026
# Description: Defines a Song class that stores song details (title, artist, BPM, genre)
#              for use in workout playlists and analysis.


class Song:
    """
    Function: Initialize a Song object
    Parameters:
        title (str): the song title
        artist (str): the artist's name
        bpm (int): the song's tempo in beats per minute
        genre (str): the song's genre
    Returns: None
    """
    def __init__(self, title, artist, bpm, genre):
        self._title = title
        self._artist = artist
        self._bpm = bpm
        self._genre = genre

    """
    Function: Get the song title
    Parameters: None
    Returns:
        str: the song title
    """
    def get_title(self):
        return self._title

    """
    Function: Get the artist name
    Parameters: None
    Returns:
        str: the artist's name
    """
    def get_artist(self):
        return self._artist

    """
    Function: Get the BPM
    Parameters: None
    Returns:
        int: the song's beats per minute
    """
    def get_bpm(self):
        return self._bpm

    """
    Function: Get the genre
    Parameters: None
    Returns:
        str: the song's genre
    """
    def get_genre(self):
        return self._genre

    """
    Function: Return a readable string of the song
    Parameters: None
    Returns:
        str: a formatted description of the song
    """
    def __str__(self):
        return f"\"{self._title}\" by {self._artist} ({self._bpm} bpm, {self._genre})"

    """
    Function: Return a string that can recreate the Song object
    Parameters:
        None
    Returns:
        str: a string showing the song details
    """
    def __repr__(self):
        return f"Song('{self._title}', '{self._artist}', {self._bpm}, '{self._genre}')"

    """
    Function: Compare two songs by title and artist
    Parameters:
        other (Song): another Song object
    Returns:
        bool: True if same title and artist, False otherwise
    """
    def __eq__(self, other):
        return isinstance(other, Song) and \
               self._title == other._title and \
               self._artist == other._artist
