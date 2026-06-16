# FIRST WORKING NUMBER:
# Sum of all digits in date of birth

def calculate_first_number(date_of_birth):
    digits = []

    for char in date_of_birth:
        if char.isdigit():
            digits.append(int(char))

    return sum(digits)

# SECOND WORKING NUMBER:
# Sum of digits of the first working number


def calculate_second_number(first_number):
    digits = []

    for char in str(first_number):
        digits.append(int(char))

    return sum(digits)

# THIRD WORKING NUMBER:
# The difference between first number minus doubled first digit of birth day


def calculate_third_number(first_number, date_of_birth):
    day = int(date_of_birth[8:10])
    first_digit = int(str(day)[0])
    doubled_digit = first_digit * 2

    return first_number - doubled_digit

# FOURTH WORKING NUMBER
# Sum of digits of the third working number


def calculate_fourth_number(third_number):
    digits = []

    for char in str(third_number):
        digits.append(int(char))

    return sum(digits)
