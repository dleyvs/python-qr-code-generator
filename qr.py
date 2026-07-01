from constants import *
from matrix import QRMatrix
from encoder import *
from galois import *
from reed_solomon import *
from renderer import save_png
from mask import mask_bit, calculate_penalty

class QRGenerator:
    def __init__(self, version=VERSION, error_correction = "L"):
        self.version = version
        self.error_correction = error_correction
        self.size = 17 + version * 4

        self.text = ""
        self.qr_matrix = None
        self.data_codewords = []
        self.ecc_codewords = []
        self.all_codewords = []
        self.all_bits = ""

    def encode(self, text):
        self.text = text

        bits = encode_byte_mode(text)
        bits = add_pad_bytes(bits, DATA_CODEWORDS)

        self.data_codewords = bits_to_codewords(bits)

        exp, log = create_galois_tables()
        generator = build_generator_polynomial(ECC_CODEWORDS, exp, log)

        self.ecc_codewords = generate_error_correction(
            self.data_codewords,
            ECC_CODEWORDS,
            generator,
            exp,
            log
        )

        self.all_codewords = self.data_codewords + self.ecc_codewords
        self.all_bits = codewords_to_bits(self.all_codewords)

    def build_matrix(self):
        self.qr_matrix = QRMatrix(self.size)

        self.qr_matrix.draw_finder(0, 0)
        self.qr_matrix.draw_finder(0, self.size - 7)
        self.qr_matrix.draw_finder(self.size - 7, 0)

        self.qr_matrix.draw_timing_patterns()
        self.qr_matrix.reserve_format_info()
        self.qr_matrix.draw_dark_module()

        self.qr_matrix.draw_alignment_pattern(18, 18)

        self.qr_matrix.place_data_bits(self.all_bits)

    def apply_mask(self, mask_number = 0):
        self.qr_matrix.apply_mask(mask_number, mask_bit)

    def save_png(self, filename = "qr_output.png"):
        save_png(self.qr_matrix, filename)

    def print_terminal(self):
        self.qr_matrix.print()
    def generate(self, text):
        self.encode(text)
        self.build_matrix()
        self.choose_best_mask()

        #self.apply_mask(0)

    def generate_all_masks(self):
        if self.qr_matrix is None:
            raise ValueError("QR matrix has not been built yet. Run generate() first.")

        masked_versions = []

        for mask in range(8):
            matrix_copy = self.qr_matrix.copy()
            matrix_copy.apply_mask(mask, mask_bit)
            masked_versions.append(matrix_copy)

        return masked_versions
    def save_all_masks(self):
        matrices = self.generate_all_masks()

        for i, matrix in enumerate(matrices):
            save_png(matrix, f"mask{i}.png")

    def choose_best_mask(self):
        best_mask = 0
        best_score = None

        for mask in range(8):
            matrix_copy = self.qr_matrix.copy()
            matrix_copy.apply_mask(mask, mask_bit)

            score = calculate_penalty(matrix_copy)

            print(f"Mask {mask}: score: {score}")

            if best_score is None or score < best_score:
                best_score = score
                best_mask = mask

        print("Best Mask:", best_mask)

        self.apply_mask(best_mask)
        self.write_format_info(best_mask)
    def write_format_info(self, mask_number):
        format_lookup = {
            0: "111011111000100",
            1: "111001011110011",
            2: "111110110101010",
            3: "111100010011101",
            4: "110011000101111",
            5: "110001100011000",
            6: "110110001000001",
            7: "110100101110110",
        }
        format_bits = format_lookup[mask_number]
        self.qr_matrix.write_format_info(format_bits)