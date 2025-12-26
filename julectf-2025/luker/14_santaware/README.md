# santaware

Mr Elfious has run a strange programme which it supposes to sort the current present list. However, he cannot open the current letters... Can you help him resolve this issue before Santa returns from his lunch break?

[⬇️ santaware.zip](./santaware.zip)

# Writeup

We got a zip files with a lot of `.enc` files and a python script `santaenc.py` which is used to encrypt the files. The script is as follows:

```python
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

key = os.urandom(16)
dr = 'presents/'
files = os.listdir(os.curdir+'/'+dr)

targets = sorted([f for f in files if f.endswith('.txt') or f.endswith('.png')])

for i, f in enumerate(targets):
  if f.endswith('.txt') or f.endswith('.png'):
    cipher = AES.new(key, AES.MODE_ECB)
    with open(dr+f, 'rb') as fr:
      with open(f+'.enc', 'wb') as fw:
        padded = pad(fr.read(), 16)
        fw.write(bytes([key[i]]) + cipher.encrypt(padded))

print("[+] Santaware rocks!")
```

It seems to write the key as the first byte of each encrypted file and it even sort the files so we can easily reconstruct the key. But there is only 14 files and the key is 16 bytes long. So when we have reconstructed the key we need to brute the last two bytes. This is simple enough as we have one png file which we can check the header for to validate the correct key.

```python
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
```

Running it produces this:

```bash
 $ python3 santdec.py
[+] Extracted key: dccf295664a27a378adc0217698a0000
[+] PNG header matched, verifying all files...
[+] Current key guess: dccf295664a27a378adc0217698a5dfe
[+] All files decrypted successfully!
[+] Santaware sucks!
```

Now I can open the PNG file and see the flag is hidden there

![Flag in PNG](./assets/little-hax0r.png)

# Flag

```
JUL{santaware_down_time_for_gifts}
```