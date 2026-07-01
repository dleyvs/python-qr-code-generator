def encode_byte_mode(text):
    bits = ""

    # 1 mode indicator for BYTE mode
    bits += "0100"

    #2. character count indicator
    # for QR Versions 1-9 in BYTE Mode, this is 8 bits
    bits += format(len(text), "08b")

    #3 convert each character to 8 bit binary
    for character in text:
        bits += format(ord(character), "08b")

    #4 terminator: up to four 0's
    bits += "0000"

    #5 pad to multiple of 8
    while len(bits) % 8 != 0:
        bits += "0"
    return bits

def add_pad_bytes(bits, total_data_codewords):
    """
    Pads the bit stream until it reaches the required number of date codewords.
    """
    PAD0 = "11101100" # 0xEC
    PAD1 = "00010001" # 0x11
    required_bits = total_data_codewords * 8

    use_first = True

    while len(bits) < required_bits:
        if use_first:
            bits += PAD0
        else:
            bits += PAD1

        use_first = not use_first

    return bits[:required_bits]
def bits_to_codewords(bits):
    codewords = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i + 8]
        codewords.append(int(byte, 2))

    return codewords
def codewords_to_bits(codewords):
    bits = ""

    for codeword in codewords:
        bits += format(codeword, "08b")

    return bits