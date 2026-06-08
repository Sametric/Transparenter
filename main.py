from PIL import Image

address = input("Please enter your image path: ")

img = Image.open(address).convert("RGBA")
pixels = img.load()

width, height = img.size

for y in range(height):
    for x in range(width):
        r, g, b, a = pixels[x, y]
        if (r, g, b) == (255, 255, 255):
            pixels[x, y] = (255, 255, 255, 0)

img.save("transparent.png")

print("Saved as transparent.png")