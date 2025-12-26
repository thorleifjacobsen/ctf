import base64

KEY = 1_000_000_000
xor_key = KEY % 123

s = (
    "=kc86vOFEczPvg1R3ZGbcaYtlqq2cev5vzRDhJCBfl0dlVpyJWL"
    "pRvdn4L+EU9QPmMAQP9HZUO4i8m62CDf+pbxB1ojKMckd+tDmCe"
    "L9vm9x4Du4awAN21iXJZ3ZWyp31aa0d/M+lLxHI0DJTdUTuUGkF"
    "qdusWdwPnf6FJAZ/kyVFVnKpRJhzu7rYTs8jneHHQWIigVT3FDb"
)

# reverse string, base64-decode
data = base64.b64decode(s[::-1])

# stage1: XOR each byte with (0x5A ^ (i*13))
stage1_bytes = bytearray()
for i, b in enumerate(data):
    mask = 0x5A ^ ((i * 13) & 0xFF)
    stage1_bytes.append(b ^ (mask & 0xFF))

# Convert to hex strings
hex_str = stage1_bytes.decode("utf-8")

# convert hex string -> bytes
raw = bytearray.fromhex(hex_str)

# Finally xor with xor_key
out = bytearray()
for b in raw:
    out.append(b ^ xor_key)

flag = out.decode("utf-8")
print(flag)
