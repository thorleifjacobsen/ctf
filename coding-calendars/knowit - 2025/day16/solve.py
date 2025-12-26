from PIL import Image

input = open('input.txt', 'r').read().strip().split(' ')

width = 1024
height = 1024

buf = bytearray(width * height * 4)
# Fill all white
for i in range(width * height):
    byte = i * 4
    buf[byte:byte+4] = bytes((255, 255, 255, 255))

for val in input:
    coords, hexcolor = val.split("](")
    coords = coords[1:]  # remove leading [
    hexcolor = hexcolor[:-1]  # remove trailing )
    
    x_str, y_str = coords.split(",")
    x = int(x_str)
    y = int(y_str)
    
    v = int(hexcolor, 16)
    r = (v >> 16) & 0xff
    g = (v >> 8) & 0xff
    b = v & 0xff
    
    byte = ( y * width + x ) * 4
    buf[byte:byte+4] = bytes((r, g, b, 255))

img = Image.frombytes('RGBA', (width, height), bytes(buf))
img.save('output.png')
print("Saved image to: output.png")