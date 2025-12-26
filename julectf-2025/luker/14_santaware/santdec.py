import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

key = bytearray(16)
dr = 'santaware'
files = os.listdir(os.curdir+'/'+dr)
targets = sorted([f for f in files if f.endswith('.enc')])

# Extract the first 14 bytes of the key
for i, f in enumerate(targets):
  if f.endswith('.enc'):
    with open(dr+'/'+f, 'rb') as fr:
      key_byte = fr.read(1)
      key[i] = key_byte[0]
    
print(f"[+] Extracted key: {key.hex()}")

# Find a PNG so we know the header and can verify
known_png = None
for f in targets:
    if ".png.enc" in f:
        with open(dr+'/'+f, 'rb') as fr:
            # Read all into known_png
            fr.read(1)  # skip the first byte
            known_png = fr.read()
        break

# Brute the last 2 bytes
success = False
for b15 in range(256):
    for b16 in range(256):
        key[14] = b15
        key[15] = b16
        
        cipher = AES.new(bytes(key), AES.MODE_ECB)
        decrypted = cipher.decrypt(known_png[:16])
    
        if decrypted[:8] == b'\x89\x50\x4e\x47\x0d\x0a\x1a\x0a':
            print("[+] PNG header matched, verifying all files...")
            print(f"[+] Current key guess: {key.hex()}")
            success = True
            break
    if success:
        break

# Decrypt all files with the found key
if success:
    cipher = AES.new(bytes(key), AES.MODE_ECB)
    for f in targets:
        with open(dr+'/'+f, 'rb') as fr:
            with open(f[:-4], 'wb') as fw:
                fr.read(1)  # skip the first byte
                encrypted_data = fr.read()
                decrypted_data = cipher.decrypt(encrypted_data)
                unpadded = unpad(decrypted_data, 16)
                fw.write(unpadded)

    print("[+] All files decrypted successfully!")


print("[+] Santaware sucks!")