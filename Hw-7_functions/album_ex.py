def make_album(name, album, num_songs=None):
    """
    Returns a dictionary containing information about a music album.
    """
    music_album = {
        'name' : name,
        'album' : album
    }
    if num_songs is not None:
        music_album['num_songs'] = num_songs
    return music_album

music_album1 = make_album("Taylor Swift", "1989", 13)
music_album2 = make_album('Zayn', 'Love like this', 100)
music_album3 = make_album('Arctice Monkeys', 'AM')

print (music_album1)
print (music_album2)
print (music_album3)

print (f"{music_album1['name']} - {music_album1['album']} Total release: {music_album1['num_songs']}")
print (f"{music_album2['name']} - {music_album2['album']} Total release: {music_album2['num_songs']}")
print (f"{music_album3['name']} - {music_album3['album']} Total release: {music_album3.get('num_songs', None)}")