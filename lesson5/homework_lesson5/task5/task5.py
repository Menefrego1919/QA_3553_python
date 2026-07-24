def validate_age():
    try:
        user_age = int(input("Введи свой возраст: "))

        if user_age < 0:
            raise ValueError("Age cannot be negative")
        elif user_age > 120:
            raise ValueError("Age is not realistic")

        print(f"Отлично! Ваш возраст: {user_age}")

    except ValueError as error:
        print("ValueError:", error)
validate_age()