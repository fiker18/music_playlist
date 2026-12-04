"""Demonstrate the supported operations for each playlist type."""

from main import (
    song as Song,
    singlePlaylist as SinglyPlaylist,
    doublePlaylist as DoublyPlaylist,
    circularplaylist as CircularPlaylist,
)


def describe(playlist):
    """Print the songs in playback order."""
    for track in playlist.display_playlist():
        print(f"{track.title} - {track.artist} | {track.album} | {track.duration}s")


tracks = (
    Song(1, "Dreams", "Fleetwood Mac", "Rumours", 257),
    Song(2, "Fast Car", "Tracy Chapman", "Tracy Chapman", 296),
    Song(3, "Yellow", "Coldplay", "Parachutes", 266),
)

for playlist_type in (SinglyPlaylist, DoublyPlaylist, CircularPlaylist):
    playlist = playlist_type()
    print(f"\n{playlist_type.__name__}")

    for track in tracks:
        playlist.add_song(track)
    playlist.insert_song(1, Song(4, "Harvest Moon", "Neil Young", "Harvest Moon", 305))

    print("Playlist:")
    describe(playlist)
    print("Search for 'fast car':", playlist.search_song("fast car"))
    print("Current song:", playlist.current_song())
    print("Next song:", playlist.next_song())
    if isinstance(playlist, DoublyPlaylist):
        print("Previous song:", playlist.previous_song())
    print("Total duration:", playlist.total_duration(), "seconds")

    playlist.remove_song(4)
    playlist.reverse_playlist()
    print("After removing Harvest Moon and reversing:")
    describe(playlist)
