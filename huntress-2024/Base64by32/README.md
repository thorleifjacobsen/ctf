# Base64by32

Author: @JohnHammond

This is a dumb challenge. I'm sorry.

Download the file(s) below.
Attachments: 

[base64by32.zip](./base64by32.zip)

# Writeup

Just base64 the data 32 times. I did it manually in CyberChef but could easily do it in python

```python
import base64

# Load file
with open('base64by32', 'r') as f:
    data = f.read().strip()

for i in range(32):
    data = base64.b64decode(data.encode()).decode()

print(data)
```

See [solve.py](./solve.py)

# Flag

```
flag{8b3980f3d33f2ad2f531f5365d0e3970}
```
