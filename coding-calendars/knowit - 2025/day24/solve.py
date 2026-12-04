from PIL import Image, ImageDraw
import matplotlib.pyplot as plt

# last bildet
img = Image.open("juletreet.png").convert("RGB")
draw = ImageDraw.Draw(img)

W, H = img.size

# Y-posisjon: nederste gren (juster +-10 hvis nødvendig)
y = H - 120

# 8 faste kolonner over bredden
xs = [int(W * p) for p in [0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85]]

bits = []

def is_green(p):
    r, g, b = p
    return g > 120 and g > r and g > b

for x in xs:
    p = img.getpixel((x, y))
    bit = 1 if is_green(p) else 0
    bits.append(bit)

    # tegn sirkel
    color = "lime" if bit else "red"
    draw.ellipse((x-8, y-8, x+8, y+8), outline=color, width=3)

# tegn horisontal linje
draw.line((0, y, W, y), fill="yellow", width=2)

print("Bits:", bits)
print("ASCII:", chr(int("".join(map(str, bits)), 2)))

# vis bildet
plt.imshow(img)
plt.axis("off")
plt.show()
