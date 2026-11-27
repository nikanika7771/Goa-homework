# 2 
phone = {
    "model": "iPhone 15",
    "brand": "Apple",
    "price": 2500,
    "color": "Black",
    "storage": "128GB"
}

new_phone = phone.copy()
new_phone["price"] = 2800
new_phone["storage"] = "256GB"

print("phone:", phone)
print("new_phone:", new_phone)


# 3
game = {
    "title": "The Witcher 3",
    "genre": "RPG",
    "release_year": 2015,
    "developer": "CD Projekt Red",
    "rating": 9.8
}

game.update({
    "platform": "PC / Console",
    "multiplayer": False,
    "language": "English"
})

print("updated game:", game)


#  4 
countries = {
    "Georgia": "Tbilisi",
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome",
    "Japan": "Tokyo"
}

for country, capital in countries.items():
    print(f"{country} - {capital}")

print("Selected capital (Japan):", countries["Japan"])


# 5
scores = {
    "Nino": 92,
    "Giorgi": 75,
    "Mariam": 88,
    "Luka": 64,
    "Ana": 95
}

for student, score in scores.items():
    if score > 80:
        print(student)

print("Total students:", len(scores))