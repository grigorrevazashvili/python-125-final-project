from consultations.services.psychomatrix import (
    build_digit_row,
    count_digits,
)


def determine_thinking_type(date_of_birth):

    digits = build_digit_row(date_of_birth)

    counts = count_digits(digits)

    a = counts[1]
    b = counts[4]
    c = counts[7]

    k = counts[2]
    m = counts[5]
    n = counts[8]

    o = counts[3]
    p = counts[6]
    r = counts[9]

    delta = a * m - k * b

    lambda_value = (
        (a * m * r + b * n * o + k * c * p)
        -
        (o * m * c + k * b * r + a * n * p)
    )

    if delta > 0 and lambda_value == 0:
        return 6
    elif delta < 0 and lambda_value == 0:
        return 5
    elif delta == 0 and lambda_value != 0:
        return 4
    elif delta > 0 and lambda_value != 0:
        return 3
    elif delta < 0 and lambda_value != 0:
        return 2
    else:
        return 1
