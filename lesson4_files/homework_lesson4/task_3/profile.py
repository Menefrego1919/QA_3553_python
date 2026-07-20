import json
def save_profile(name, age , city):
    profile = {'name':name, 'age': age,'city':city}
    with open("profile.json", "w", encoding="utf-8") as file:
        json.dump(profile, file, indent=4)
save_profile("Maria", 30, "Haifa")