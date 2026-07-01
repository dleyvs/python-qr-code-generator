def create_galois_tables():
    exp = [0] * 512
    log = [0] * 256

    x = 1

    for i in range(255):
        exp[i] = x
        log[x] = i

        x <<= 1

        if x & 0x100:
            x ^= 0x11D

    for i in range(255, 512):
        exp[i] = exp[i - 255]
    return exp,log

def gf_multiply(a, b, exp, log):
    if a == 0 or b == 0:
        return 0

    return exp[log[a] + log[b]]