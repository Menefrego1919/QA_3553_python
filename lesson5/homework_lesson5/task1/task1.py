def get_list_element(items, index):
    try:
        return items[index]
    except IndexError:
        return "Index is out of range"
my_list = ["apple", "banana", "cherry"]
print(get_list_element(my_list,1))