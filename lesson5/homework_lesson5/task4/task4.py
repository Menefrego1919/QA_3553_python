def read_number():
    try:
        num = input('please enter the number  ')
        number = int(num)

        # # Альтернативный краткий вариант в одну строку:
        # # number = int(input())

        print("Number was entered successfully")
    except ValueError:
        print("Invalid number")
    finally:
        print("Program finished")
read_number()