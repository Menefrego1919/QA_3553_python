import json
#dumps() - python -> json строка ( работает со строкой)
#loads() - JSON -> python( работает со строкой)

#dump() - python ->json.file ( работает со файлом)
#load() - json.file - python ( работает со файлом)

user = {'username':'Egor','age':30,'is_admin':True}

json_string = json.dumps(user)
print(json_string)
print(type(json_string))


user = json.loads(json_string)
print()
print(user)
print(type(user))
print(user['username'])

