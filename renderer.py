def save_png(qr_matrix, filename = "qr_output.png", scale = 20, border = 4):
    from PIL import Image

    size = qr_matrix.size
    image_size = (size + border * 2) * scale

    img = Image.new("RGB", (image_size, image_size), "white")
    pixels = img.load()

    for row in range(size):
        for col in range(size):
            value = qr_matrix.matrix[row][col]

            if value == "#":
                color = (0, 0, 0)
            else:
                color = (255, 255, 255)

            start_x = (col + border) * scale
            start_y = (row + border) * scale

            for y in range(start_y, start_y + scale):
                for x in range(start_x, start_x + scale):
                    pixels[x, y] = color

    img.save(filename)