from main import (
    song as Song,
    singlePlaylist as SinglyPlaylist,
    doublePlaylist as DoublyPlaylist,
    circularplaylist as CircularPlaylist,
)


def build_playlist(playlist_type):
  
    playlist = playlist_type()
    playlist.add_song(Song(1, "A", "Artist One", "Album One", 180))
    playlist.add_song(Song(2, "B", "Artist Two", "Album Two", 240))
    playlist.add_song(Song(3, "C", "Artist Three", "Album Three", 200))
    return playlist


for playlist_type in (SinglyPlaylist, DoublyPlaylist, CircularPlaylist):
    
    empty_playlist = playlist_type()
    assert empty_playlist.current_song() is None
    empty_playlist.insert_song(0, Song(9, "First", "Artist", "Album", 60))
    assert empty_playlist.current_song().title == "First"
    empty_playlist.remove_song(9)
    assert empty_playlist.size == 0

    playlist = build_playlist(playlist_type)
    assert playlist.size == 3
    assert playlist.total_duration() == 620
    assert playlist.current_song().title == "A"
    assert [track.title for track in playlist.display_playlist()] == ["A", "B", "C"]

    playlist.add_song(Song(1, "Duplicate", "Artist", "Album", 100))
    assert playlist.size == 3
    assert [track.title for track in playlist.search_song("a")] == ["A"]
    assert playlist.search_song("missing") == []

    playlist.insert_song(1, Song(4, "Inserted", "Artist Four", "Album Four", 90))
    assert [track.title for track in playlist.display_playlist()] == ["A", "Inserted", "B", "C"]
    assert playlist.size == 4
    playlist.remove_song(4)
    playlist.insert_song(0, Song(7, "Opening", "Artist Seven", "Album Seven", 70))
    playlist.insert_song(playlist.size, Song(8, "Closing", "Artist Eight", "Album Eight", 80))
    assert [track.title for track in playlist.display_playlist()] == [
        "Opening", "A", "B", "C", "Closing"
    ]
    playlist.remove_song(7)
    playlist.remove_song(8)
    playlist.insert_song(-1, Song(5, "Invalid", "Artist", "Album", 1))
    playlist.insert_song(playlist.size + 1, Song(6, "Invalid", "Artist", "Album", 1))
    assert playlist.size == 3

    assert playlist.next_song().title == "B"
    playlist.remove_song(2)
    assert playlist.current_song().title == "C"
    assert playlist.total_duration() == 380
    playlist.reverse_playlist()
    assert [track.title for track in playlist.display_playlist()] == ["C", "A"]
    assert playlist.current_song().title == "C"

    playlist.remove_song(3)
    assert playlist.current_song().title == "A"
    playlist.remove_song(1)
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None
    assert playlist.size == 0
    assert playlist.display_playlist() == []
    assert playlist.total_duration() == 0
    assert playlist.current_song() is None
    assert playlist.next_song() is None
    playlist.reverse_playlist()
    playlist.remove_song(99)
    print(playlist_type.__name__, "passed")


singly = build_playlist(SinglyPlaylist)
singly.next_song()
singly.next_song()
assert singly.next_song().title == "C"
assert singly.current_song().title == "C"

doubly = build_playlist(DoublyPlaylist)
assert doubly.previous_song().title == "A"
doubly.next_song()
doubly.next_song()
assert doubly.previous_song().title == "B"
assert doubly.head.previous is None
assert doubly.tail.next is None

circular = build_playlist(CircularPlaylist)
circular.next_song()
circular.next_song()
assert circular.next_song().title == "A"
assert circular.tail.next is circular.head
node = circular.head
for _ in range(circular.size):
    node = node.next
assert node is circular.head

single_item = CircularPlaylist()
single_item.add_song(Song(10, "Solo", "Artist", "Album", 120))
assert single_item.head is single_item.tail
assert single_item.tail.next is single_item.head
assert single_item.next_song().title == "Solo"
single_item.remove_song(10)
assert single_item.head is single_item.tail is single_item.current is None

print("Tests passed successfully")
