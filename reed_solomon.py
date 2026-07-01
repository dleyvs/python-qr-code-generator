def polynomial_multiply(poly1, poly2, exp, log):
    result = [0] * (len(poly1) + len(poly2) - 1)

    for i in range(len(poly1)):
        for j in range(len(poly2)):
            result[i + j] ^= gf_multiply(poly1[i], poly2[j], exp, log)

    return result


def gf_multiply(a, b, exp, log):
    if a == 0 or b == 0:
        return 0

    return exp[log[a] + log[b]]

def build_generator_polynomial(degree, exp, log):
    generator = [1]

    for i in range(degree):
        term = [1, exp[i]]
        generator = polynomial_multiply(generator, term, exp, log)
    return generator
def generate_error_correction(data_codewords, ecc_count, generator, exp, log):
    message = data_codewords + [0] * ecc_count
    for i in range(len(data_codewords)):
        coefficient = message[i]

        if coefficient != 0:
            for j in range(len(generator)):
                message[i + j] ^= gf_multiply(generator[j], coefficient, exp, log)

    return message[-ecc_count:]