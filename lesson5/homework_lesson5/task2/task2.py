def get_user_data(user, key):
    try:
        return user[key]
    except KeyError:
        return "Key was not found"
user_info = {"name": "Valentine", "age": 28}
print(get_user_data(user_info, "name"))