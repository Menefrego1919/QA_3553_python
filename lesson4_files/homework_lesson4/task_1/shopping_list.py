def save_shopping_list(items):
    with open('shopping.txt', 'w', encoding='utf-8') as file:
        for item in items:
            file.write(item + '\n')

items = ["Milk", "Bread", "Apples", "Coffee"]
save_shopping_list(items)