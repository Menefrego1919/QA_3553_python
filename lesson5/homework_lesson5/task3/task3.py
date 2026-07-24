def calculate_average(first_value, second_value):
    try:
        val1 = float(first_value)
        val2 = float(second_value)
        return (val1 + val2) / 2
    except ValueError:
        return "Value must be a number"
    except TypeError:
        return "Invalid data type"
print(calculate_average(10, 20))
