from qr import QRGenerator

def main():
    qr = QRGenerator()

    qr.generate("https://supplypartnerllc.com/")

    qr.save_all_masks()
    print("Saved all masks")

    qr.print_terminal()
    qr.save_png("qr_output.png")

    print("Saved qr_output.png")

if __name__ == "__main__":
    main()