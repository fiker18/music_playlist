# Music Playlist Engine

A Python project exploring how linked lists can be used in a music playlist. Each song stores an ID, title, artist, album, and duration, and the same playlist operations are implemented using three different list structures.

## What it can do

- Add songs, insert them at a chosen position, and remove them by ID.
- Search by title, display the playlist, and calculate its total duration.
- Navigate between songs and reverse the playlist.
- Compare singly linked, doubly linked, and circular playlist behavior. The circular playlist wraps around during playback.

## Project files

| File | Purpose |
| --- | --- |
| [main.py](main.py) | Song, node, and playlist implementations. |
| [demo.py](demo.py) | Example showing the playlist operations in action. |
| [testPlaylist.py](testPlaylist.py) | Assertion-based checks for playlist behavior and edge cases. |
| [Documentation.pdf](Documentation.pdf) | Design diagrams, complexity analysis, and test report. |

## Run it

You need Python 3; no third-party packages are required. From the project folder, run the demo:

```bash
python3 demo.py
```

Run the assertion checks with:

```bash
python3 testPlaylist.py
```

## Report

The [project report](Documentation.pdf) describes how the three linked-list designs work, compares their time and memory complexity, and records **29 passing test runs**.
