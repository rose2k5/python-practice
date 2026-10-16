def city_country(name, city):
    city_country = (f"{name}, {city}")
    return city_country.title()
print(city_country("Santigo", "chile"))
# using dictionary method
def city_country(name, city):
    location = {
        "city": "city",
        "country": "country"
    }
    return f"{location["city"]}, {location["country"]}"


def make_album(artist_name, album_title, number_of_songs = "None"):
    album_info = {
        "artist_name": artist_name,
        "album_title": album_title
    }
    if number_of_songs:
        album_info["number_of_songs"] = number_of_songs
    return album_info

while True:
    artist_name = input("Enter artist name: or type 'q' to quit: ")
    if artist_name == "q":
        break
    album_title = input("Enter album title: OR TYPE 'q' to quit: ")
    if artist_name == "q":
        break
    album_info = make_album(artist_name, album_title)
    print(album_info)
