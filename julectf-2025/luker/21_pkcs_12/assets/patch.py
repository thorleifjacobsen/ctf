from pathlib import Path
import sys

# Get first argument as input file  
input_file = sys.argv[1] if len(sys.argv) > 1 else "wayne.p12"
output_file = input_file.replace(".p12", "_patched.p12")

def read_len(b, i):
    first = b[i]
    if first < 0x80:
        return first, 1
    n = first & 0x7F
    return int.from_bytes(b[i+1:i+1+n], "big"), 1 + n

def write_len(orig_len_bytes, new_len):
    if orig_len_bytes == 1:
        if new_len >= 0x80:
            raise ValueError("New length no longer fits short-form")
        return bytes([new_len])
    n = orig_len_bytes - 1
    if new_len >= (1 << (8*n)):
        raise ValueError("New length no longer fits existing long-form size")
    return bytes([0x80 | n]) + new_len.to_bytes(n, "big")

p = Path(input_file).read_bytes()
if p[0] != 0x30:
    raise SystemExit("Top-level is not ASN.1 SEQUENCE (0x30)")

L, Llen = read_len(p, 1)
hdr = 1 + Llen
end = hdr + L

fake = b"\x04\x00"  # empty OCTET STRING (NOT macData)

out = bytearray(p[:end] + fake + p[end:])
out[1:1+Llen] = write_len(Llen, L + len(fake))

Path(output_file).write_bytes(out)
print(f"Wrote {output_file}")