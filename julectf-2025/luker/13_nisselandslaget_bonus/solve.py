import sys, mmap
from PIL import Image

# Setup parameters
width=4500
height=3001
total_pixels = width * height
total_bytes_needed = total_pixels * 4
known_layer_pattern = b'\x00\x00\x00\x00' * width * (height // 10 * 2)
dump_file = "./paintdotnet.DMP"

# Memory-map the dump file
with open(dump_file, "rb") as f:
    mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
print("Searching for pattern (this may take a moment)...")
pos = mm.find(known_layer_pattern)

if pos == -1:
    print("Pattern not found in dump file.")
    mm.close()
    sys.exit(1)

print(f"Pattern found at offset {pos} (0x{pos:x})")

# Extract available bytes from that start
available = len(mm) - pos
read_len = min(total_bytes_needed, available)
image_data = mm[pos:pos + read_len]
mm.close()

print(f"len(image_data)={len(image_data)}")

out_path = "carve_output.png"
# prepare destination buffer filled with transparent
buf = bytearray(b'\x00\x00\x00\x00' * total_pixels)

# BGRA32; convert to RGBA while copying
for i in range(total_pixels):
    src_off = i * 4
    dst_off = i * 4
    b, g, r, a = image_data[src_off:src_off+4]
    buf[dst_off:dst_off+4] = bytes((r, g, b, a))

# Build image and save
img = Image.frombytes('RGBA', (width, height), bytes(buf))
img.save(out_path)
print("Saved image to:", out_path)

