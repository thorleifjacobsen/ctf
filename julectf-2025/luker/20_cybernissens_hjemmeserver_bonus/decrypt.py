hexdata = "56696d43727970747e303221d5d49a0d661d9837307afc084367d2e0453a1f22e51a90b562301126f01898a87526137ddf1796bc6a260f6ada179fbc63314f6ac60390b76b6e3026e41e98b56149"
data = bytes.fromhex(hexdata)

assert data[:12] == b"VimCrypt~02!"
salt = data[12:20]
cipher = data[20:]

# plaintext starter ikke helt i begynnelsen av cipher i denne filen:
# den starter etter 8 bytes "seed/prefix"
start = 8

known = b"Cyberlan"                  # 8 bytes
c0 = cipher[start:start+8]           # tilsvarende ciphertext-blokk
ks = bytes(a ^ b for a, b in zip(c0, known))  # “keystream” (gjenbrukes)

# dekrypter første 64 bytes av plaintext-området
pt = bytearray()
for i in range(0, 64, 8):
    block = cipher[start+i:start+i+8]
    pt.extend(bytes(a ^ b for a, b in zip(block, ks)))

print(pt.decode())
