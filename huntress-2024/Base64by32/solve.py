import base64

# Load file
with open('base64by32', 'r') as f:
    data = f.read().strip()

for i in range(32):
    data = base64.b64decode(data.encode()).decode()

print(data)