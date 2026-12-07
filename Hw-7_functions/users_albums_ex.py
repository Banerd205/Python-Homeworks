def make_album(artist_name, album_title, number_of_tracks=None):

    album = {
        'artist_name' : artist_name.title(),
        'album_title' : album_title.title()
    }
    if number_of_tracks:
        album['number_of_tracks'] = number_of_tracks
    return album

while True:
    print ("\nPlease tell me the artist name and ablum title: ")
    print ("(enter 'quite' or 'exit' to stop: ")

    artist_name = input("Artist name: ")
    if artist_name.lower() == 'quite' or artist_name.lower() == 'exit':
        break

    album_title = input("Album title: ")
    if album_title.lower() == 'quite' or album_title.lower() == 'exit':
        break

    albums = make_album(artist_name, album_title)
    print(f"\n{albums['artist_name'].title()}, {albums['album_title'].title()}")