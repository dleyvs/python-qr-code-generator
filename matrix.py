class QRMatrix:
    def __init__(self, size):
        self.size = size
        self.matrix = [[" " for _ in range(size)] for _ in range(size)]
        self.reserved = [[False for _ in range(size)] for _ in range(size)]

    def set_module(self, row, col, value, is_reserved=True):
        self.matrix[row][col] = value
        if is_reserved:
            self.reserved[row][col] = True

    def draw_finder(self, row, col):
        for r in range(row - 1, row + 8):
            for c in range(col - 1, col + 8):
                if 0 <= r < self.size and 0 <= c < self.size:
                    self.set_module(r, c, " ", True)

        pattern = [
            "#######",
            "#     #",
            "# ### #",
            "# ### #",
            "# ### #",
            "#     #",
            "#######"
        ]
        for r in range(7):
            for c in range(7):
                self.set_module(row + r, col + c, pattern[r][c], True)
    def draw_timing_patterns(self):
        for col in range(8, self.size - 8):
            value = "#" if col % 2 == 0 else " "
            self.set_module(6, col, value)

        for row in range(8, self.size - 8):
            value = "#" if row % 2 == 0 else " "
            self.set_module(row, 6, value)

    def reserve_format_info(self):
        for i in range(9):
            if i != 6:
                self.set_module(8, i, ".", True)
                self.set_module(i, 8, ".", True)

        for col in range(self.size - 8, self.size):
            self.set_module(8, col, ".", True)

        for row in range(self.size - 8, self.size):
            self.set_module(row, 8, ".", True)

    def draw_dark_module(self):
        self.set_module(4 * 2 + 9, 8, "#", True)

    def count_empty_data_spaces(self):
        count = 0

        for row in range(self.size):
            for col in range(self.size):
                if (not self.reserved[row][col]) and (self.matrix[row][col] == " "):
                    count += 1

        return count

    def place_data_bits(self, bits):
        bit_index = 0
        direction = -1
        col = self.size - 1

        while col > 0:
            if col == 6:
                col -= 1

            row = self.size - 1 if direction == -1 else 0

            while 0 <= row < self.size:
                for offset in range(2):
                    current_col = col - offset

                    if not self.reserved[row][current_col]:
                        if bit_index < len(bits):
                            self.matrix[row][current_col] = "#" if bits[bit_index] == "1" else " "
                            bit_index += 1

                row += direction

            direction *= -1
            col -= 2

        return bit_index

    def print(self):
        for row in self.matrix:
            print("".join(row))
    def apply_mask(self, mask_number, mask_bit_function):
        for row in range(self.size):
            for col in range(self.size):
                if not self.reserved[row][col]:
                    if mask_bit_function(mask_number, row, col):
                        self.matrix[row][col] = " " if self.matrix[row][col] == "#" else "#"
    def copy(self):
        new_matrix = QRMatrix(self.size)

        new_matrix.matrix = [row[:] for row in self.matrix]
        new_matrix.reserved = [row[:] for row in self.reserved]

        return new_matrix
    def write_format_info(self, format_bits):

        positions_1 = [
            (8, 0), (8, 1), (8, 2), (8, 3), (8, 4), (8, 5),
            (8, 7), (8, 8), (7, 8),
            (5, 8), (4, 8), (3, 8), (2, 8), (1, 8), (0, 8)
        ]
        positions_2 = [
            (self.size - 1, 8), (self.size - 2, 8), (self.size - 3, 8),
            (self.size - 4, 8), (self.size - 5, 8), (self.size - 6, 8),
            (self.size - 7, 8),
            (8, self.size - 8),(8, self.size - 7), (8, self.size - 6),
            (8, self.size - 5),(8, self.size - 4),(8, self.size - 3),
            (8, self.size - 2),(8, self.size - 1)
        ]
        for i, bit in enumerate(format_bits):
            value = "#" if bit == "1" else " "
            self.set_module(positions_1[i][0], positions_1[i][1], value, True)
            self.set_module(positions_2[i][0], positions_2[i][1], value, True)

    def draw_alignment_pattern(self, center_row, center_col):
        pattern = [
            "#####",
            "#   #",
            "# # #",
            "#   #",
            "#####"
        ]

        start_row = center_row - 2
        start_col = center_col - 2

        for r in range(5):
            for c in range(5):
                self.set_module(
                    start_row + r,
                    start_col + c,
                    pattern[r][c],
                    True
                )
