def mask_bit(mask_number, row, col):
    if mask_number == 0:
        return (row + col) % 2 == 0
    elif mask_number == 1:
        return row % 2 == 0
    elif mask_number == 2:
        return col % 3 == 0
    elif mask_number == 3:
        return (row + col) % 3 == 0
    elif mask_number == 4:
        return ((row // 2) + (col // 3)) % 2 == 0
    elif mask_number == 5:
        return ((row * col) % 2 + (row * col) % 3) == 0
    elif mask_number == 6:
        return (((row * col) % 2 + (row * col) % 3) % 2) == 0
    elif mask_number == 7:
        return (((row + col) % 2 + (row * col) % 3) % 2) == 0

def penalty_rule_1(qr_matrix):
    score = 0
    size = qr_matrix.size

    for row in range(size):
        run_color = qr_matrix.matrix[row][0]
        run_length = 1

        for col in range(1, size):
            current = qr_matrix.matrix[row][col]

            if current == run_color:
                run_length += 1
            else:
                if run_length >= 5:
                    score += 3 + (run_length - 5)

                run_color = current
                run_length = 1

        if run_length >= 5:
            score += 3 + (run_length - 5)

    for col in range(size):
        run_color = qr_matrix.matrix[0][col]
        run_length = 1

        for row in range(1, size):
            current = qr_matrix.matrix[row][col]

            if current == run_color:
                run_length += 1
            else:
                if run_length >= 5:
                    score += 3 + (run_length - 5)

                run_color = current
                run_length = 1

        if run_length >= 5:
            score += 3 + (run_length - 5)

    return score

def calculate_penalty(qr_matrix):
    return(
        penalty_rule_1(qr_matrix)
        + penalty_rule_2(qr_matrix)
        + penalty_rule_3(qr_matrix)
        + penalty_rule_4(qr_matrix)
    )

def penalty_rule_2(qr_matrix):
    score = 0
    size = qr_matrix.size

    for row in range(size - 1):
        for col in range(size - 1):
            top_left = qr_matrix.matrix[row][col]
            top_right = qr_matrix.matrix[row][col + 1]
            bottom_left = qr_matrix.matrix[row + 1][col]
            bottom_right = qr_matrix.matrix[row + 1][col + 1]

            if (
                top_left == top_right
                and top_left == bottom_left
                and top_left == bottom_right
            ):
                score += 3

    return score

def penalty_rule_3(qr_matrix):
    score = 0
    size = qr_matrix.size

    pattern1 = ["#", " ", "#", "#", "#", " ", "#", " ", " ", " ", " "]
    pattern2 = [" ", " ", " ", " ", "#", " ", "#", "#", "#", " ", "#"]

    for row in range(size):
        for col in range(size - 10):
            sequence = [qr_matrix.matrix[row][col + i] for i in range(11)]

            if sequence == pattern1 or sequence == pattern2:
                score += 40

    for col in range(size):
        for row in range(size - 10):
            sequence = [qr_matrix.matrix[row + i][col] for i in range(11)]
            if sequence == pattern1 or sequence == pattern2:
                score += 40

    return score

def penalty_rule_4(qr_matrix):
    size = qr_matrix.size
    total_modules = size * size
    dark_module = 0

    for row in range(size):
        for col in range(size):
            if qr_matrix.matrix[row][col] == "#":
                dark_module += 1
    percent_dark = (dark_module * 100) / total_modules

    previous_multiple = int (percent_dark // 5) * 5
    next_multiple = previous_multiple + 5

    penalty1 = abs(previous_multiple - 50) // 5
    penalty2 = abs(next_multiple - 50) // 5

    return min(penalty1, penalty2) * 10