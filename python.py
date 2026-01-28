from PIL import Image

def encrypt_decrypt_image(image_path, key, output_path):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            pixels[x, y] = (r ^ key, g ^ key, b ^ key)

    img.save(output_path)
    print("Operation completed. Image saved as:", output_path)


# -------- MAIN --------
image_path = "input.jpg"      # original image
key = 50                      # secret key (0–255)
image_path = "input1.jpg"      # original image
key = 150                      # secret key (0–255)
image_path = "input3.jpg"      # original image
key = 200                      # secret key (0–255)

encrypt_decrypt_image(image_path, key, "encrypted.png")

# Run again on encrypted image with SAME key to decrypt
# encrypt_decrypt_image("encrypted.png", key, "decrypted.png")
