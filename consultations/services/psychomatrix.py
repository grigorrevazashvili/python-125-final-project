from consultations.services import calculations


def build_digit_row(date_of_birth):

    first_number = calculations.calculate_first_number(
        date_of_birth
    )

    second_number = calculations.calculate_second_number(
        first_number
    )

    third_number = calculations.calculate_third_number(
        first_number,
        date_of_birth
    )

    fourth_number = calculations.calculate_fourth_number(
        third_number
    )

    digits = []

    # Digits from date of birth
    for char in date_of_birth:
        if char.isdigit() and char != "0":
            digits.append(int(char))

    # Digits from working numbers
    for number in (
        first_number,
        second_number,
        third_number,
        fourth_number
    ):
        for char in str(number):
            if char != "0":
                digits.append(int(char))

    return digits

    # COUNT DIGITS
    # Important to count how many times each digit from 1 to 9 appears
    # in the psychomatrix digit row
    #
    # Input:
    # [1, 1, 2, 1, 9, 9, 5, 2, 8, 1, 2, 6, 8]
    #
    # Process:
    # 1. Create empty dictionary counts.
    # 2. Check every digit from 1 to 9.
    # 3. Count how many times this digit appears in the list.
    # 4. Save result into dictionary.
    # 5. Return dictionary.
    #
    # Output:
    # {
    #  1: 4,
    #  2: 3,
    #  3: 0,
    #  4: 0,
    #  5: 1,
    #  6: 1,
    #  7: 0,
    #  8: 2,
    #  9: 2
    # }


def count_digits(digits):

    counts = {}

    for number in range(1, 10):
        counts[number] = digits.count(number)

    return counts


def build_pyschomatrix(date_of_birth):

    digits = build_digit_row(date_of_birth)

    psychomatrix = count_digits(digits)

    return psychomatrix
