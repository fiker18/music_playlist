class song:
    def __init__(self, songID, title, artist, album, duration):
        self.songID = songID
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

    def __repr__(self):
        return f"{self.title} - {self.artist} | {self.album} | {self.duration}s"


class singleNode:
    def __init__(self, song, next=None):
        self.song = song
        self.next = next


class singlePlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def add_song(self, song):
        self.insert_song(self.size, song)

    def insert_song(self, position, song):
        if type(song.songID) not in (int, str):
            print("Invalid song ID.")
            return
        if type(song.duration) != int or song.duration <= 0:
            print("Invalid duration.")
            return

        current = self.head
        while current is not None:
            if current.song.songID == song.songID:
                print("error song already exists.")
                return
            current = current.next

        if type(position) != int:
            print("Index out of range")
            return
        if position > self.size:
            print("Index out of range")
            return
        if position < 0:
            print("Index cannot be negative")
            return

        newSong = singleNode(song)

        if position == 0:
            newSong.next = self.head
            self.head = newSong
            if self.tail is None:
                self.tail = newSong
            if self.current is None:
                self.current = newSong
        elif position == self.size:
            self.tail.next = newSong
            self.tail = newSong
        else:
            current = self.head
            counter = 0
            while counter < position - 1:
                current = current.next
                counter += 1
            newSong.next = current.next
            current.next = newSong

        self.size += 1
        return

    def remove_song(self, song_id):
        current = self.head
        previous = None

        while current is not None:
            if current.song.songID == song_id:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current is self.tail:
                    self.tail = previous

                if self.current is current:
                    if current.next is not None:
                        self.current = current.next
                    else:
                        self.current = previous

                self.size -= 1
                return

            previous = current
            current = current.next

        print("No song found.")
        return

    def search_song(self, title):
        current = self.head
        songs = []

        while current is not None:
            if current.song.title.casefold() == title.casefold():
                songs.append(current.song)
            current = current.next
        return songs

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            print("No available songs")
        elif self.current.next is None:
            print("You've reached the end of the Playlist.")
        else:
            self.current = self.current.next
            print(f"current playing song {self.current.song}")
        return self.current_song()

    def display_playlist(self):
        current = self.head
        songs = []

        while current is not None:
            songs.append(current.song)
            current = current.next
        return songs

    def total_duration(self):
        total_duration = 0
        current = self.head

        while current is not None:
            total_duration += current.song.duration
            current = current.next
        return total_duration

    def reverse_playlist(self):
        previous = None
        current = self.head
        oldHead = self.head

        while current is not None:
            nextNode = current.next
            current.next = previous
            previous = current
            current = nextNode

        self.head = previous
        self.tail = oldHead
        return


class DoubleNode:
    def __init__(self, song, next=None, previous=None):
        self.song = song
        self.next = next
        self.previous = previous


class doublePlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def add_song(self, song):
        self.insert_song(self.size, song)

    def insert_song(self, position, song):
        if type(song.songID) not in (int, str):
            print("Invalid song ID.")
            return
        if type(song.duration) != int or song.duration <= 0:
            print("Invalid duration.")
            return

        current = self.head
        while current is not None:
            if current.song.songID == song.songID:
                print("error song already exists.")
                return
            current = current.next

        if type(position) != int:
            print("Index out of range")
            return
        if position > self.size:
            print("Index out of range")
            return
        if position < 0:
            print("Index cannot be negative")
            return

        newSong = DoubleNode(song)

        if position == 0:
            newSong.next = self.head
            if self.head is None:
                self.tail = newSong
            else:
                self.head.previous = newSong
            self.head = newSong
            if self.current is None:
                self.current = newSong
        elif position == self.size:
            newSong.previous = self.tail
            self.tail.next = newSong
            self.tail = newSong
        else:
            nextNode = self.head
            counter = 0

            while counter < position:
                nextNode = nextNode.next
                counter += 1

            previousNode = nextNode.previous
            newSong.previous = previousNode
            newSong.next = nextNode
            previousNode.next = newSong
            nextNode.previous = newSong

        self.size += 1
        return

    def remove_song(self, song_id):
        current = self.head

        while current is not None:
            if current.song.songID == song_id:
                nextNode = current.next
                previousNode = current.previous

                if previousNode is None:
                    self.head = nextNode
                else:
                    previousNode.next = nextNode

                if nextNode is None:
                    self.tail = previousNode
                else:
                    nextNode.previous = previousNode

                if self.current is current:
                    self.current = nextNode if nextNode is not None else previousNode

                self.size -= 1
                return

            current = current.next

        print("No song found.")
        return

    def search_song(self, title):
        current = self.head
        songs = []

        while current is not None:
            if current.song.title.casefold() == title.casefold():
                songs.append(current.song)
            current = current.next
        return songs

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            print("No available songs")
        elif self.current.next is None:
            print("You've reached the end of the Playlist.")
        else:
            self.current = self.current.next
        return self.current_song()

    def previous_song(self):
        if self.current is None:
            print("No available songs")
        elif self.current.previous is None:
            print("You've reached the beginning of the Playlist.")
        else:
            self.current = self.current.previous
        return self.current_song()

    def display_playlist(self):
        current = self.head
        songs = []

        while current is not None:
            songs.append(current.song)
            current = current.next
        return songs

    def total_duration(self):
        total_duration = 0
        current = self.head

        while current is not None:
            total_duration += current.song.duration
            current = current.next
        return total_duration

    def reverse_playlist(self):
        current = self.head

        while current is not None:
            nextNode = current.next
            current.next = current.previous
            current.previous = nextNode
            current = nextNode

        self.head, self.tail = self.tail, self.head
        return


class circularNode:
    def __init__(self, song, next=None):
        self.song = song
        self.next = next


class circularplaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def add_song(self, song):
        self.insert_song(self.size, song)

    def insert_song(self, position, song):
        if type(song.songID) not in (int, str):
            print("Invalid song ID.")
            return
        if type(song.duration) != int or song.duration <= 0:
            print("Invalid duration.")
            return

        current = self.head
        counter = 0
        while current is not None and counter < self.size:
            if current.song.songID == song.songID:
                print("error song already exists.")
                return
            current = current.next
            counter += 1

        if type(position) != int:
            print("Index out of range")
            return
        if position > self.size:
            print("Index out of range")
            return
        if position < 0:
            print("Index cannot be negative")
            return

        newSong = circularNode(song)

        if self.size == 0:
            self.head = newSong
            self.tail = newSong
            self.current = newSong
            newSong.next = newSong
        elif position == 0:
            newSong.next = self.head
            self.head = newSong
            self.tail.next = self.head
        elif position == self.size:
            newSong.next = self.head
            self.tail.next = newSong
            self.tail = newSong
        else:
            previousNode = self.head
            counter = 0

            while counter < position - 1:
                previousNode = previousNode.next
                counter += 1

            newSong.next = previousNode.next
            previousNode.next = newSong

        self.size += 1
        return

    def remove_song(self, song_id):
        previousNode = self.tail
        current = self.head
        counter = 0

        while counter < self.size:
            if current.song.songID == song_id:
                if self.size == 1:
                    self.head = None
                    self.tail = None
                    self.current = None
                else:
                    nextNode = current.next
                    previousNode.next = nextNode

                    if current is self.head:
                        self.head = nextNode
                    if current is self.tail:
                        self.tail = previousNode
                    self.tail.next = self.head

                    if self.current is current:
                        self.current = nextNode

                self.size -= 1
                return

            previousNode = current
            current = current.next
            counter += 1

        print("No song found.")
        return

    def search_song(self, title):
        current = self.head
        songs = []
        counter = 0

        while current is not None and counter < self.size:
            if current.song.title.casefold() == title.casefold():
                songs.append(current.song)
            current = current.next
            counter += 1
        return songs

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            print("No available songs")
        else:
            self.current = self.current.next
        return self.current_song()

    def display_playlist(self):
        current = self.head
        songs = []
        counter = 0

        while current is not None and counter < self.size:
            songs.append(current.song)
            current = current.next
            counter += 1
        return songs

    def total_duration(self):
        total_duration = 0
        current = self.head
        counter = 0

        while current is not None and counter < self.size:
            total_duration += current.song.duration
            current = current.next
            counter += 1
        return total_duration

    def reverse_playlist(self):
        if self.size < 2:
            return

        previousNode = self.tail
        current = self.head
        oldHead = self.head
        counter = 0

        while counter < self.size:
            nextNode = current.next
            current.next = previousNode
            previousNode = current
            current = nextNode
            counter += 1

        self.head = self.tail
        self.tail = oldHead
        self.tail.next = self.head
        return
