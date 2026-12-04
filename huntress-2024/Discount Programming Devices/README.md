# Discount Programming Devices

449 points - Malware - 102 Solves

Author: @sudo_Rem

I used a tool on the internet to obfuscate my script!
But I lost it, and I don't know how to get it back.
Maybe you can help?

Attachments:

[⬇️ oops.py](./oops.py)

# Writeup

The file is a one liner python script:

```python
_ = lambda __ : __import__('zlib').decompress(__import__('base64').b64decode(__[::-1]));exec((_)(b'==gP54lIP4///+M/1+GMvNce/...'))
```

So the data is reversed, base64 decoded and zlib decompressed before it is executed. Doing that once just gives a new `exec((_)(b'...'))` with the same trick, so it is layers on layers.

Instead of running `exec` I made [solve.py](./solve.py) which loops and decodes until the string no longer starts with `exec`:

```python
def decode(str):
    str = str[::-1]
    str = base64.b64decode(str)
    str = zlib.decompress(str)
    str = str.decode()
    return str

while str.startswith("exec"):
    str = str.split("exec((_)(b'")[1].split("'))")[0]
    str = decode(str)

print(str)
```

After 50 layers the final script is:

```python
import base64
import zlib

print(zlib.decompress(base64.b64decode(b'eJxLy0lMrzYyNTFOSzNMNTc0SXI2Sk2yTEsztzA0sjAyNjK3ME1MqQUA4D4LDA==')).decode())
```

Decompressing that gives the flag.

# Flag

```
flag{2543ff1e714bC2eb9ff78128232785ad}
```
