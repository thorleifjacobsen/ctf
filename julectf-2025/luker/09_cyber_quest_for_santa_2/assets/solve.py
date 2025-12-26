import itertools
import hashlib
import base64
from Crypto.Cipher import AES

# Stolen from ChatGPT
def aes_decrypt(cipher_b64: str, password: str) -> str:
    raw = base64.b64decode(cipher_b64)
    salt = raw[8:16]
    data = raw[16:]

    d = b""
    prev = b""
    pw = password.encode()

    while len(d) < 48:  # 32 key + 16 iv (OpenSSL style)
        prev = hashlib.md5(prev + pw + salt).digest()
        d += prev

    key = d[:32]               # ECB ignores IV
    cipher = AES.new(key, AES.MODE_ECB)
    pt = cipher.decrypt(data)

    return pt[:-pt[-1]].decode()

# Stolen from Copilot
def substitute_cipher(data: str, a: str, b: str) -> str:
    a = a.lower() + a.upper()
    b = b.lower() + b.upper()
    trans_table = str.maketrans(a + b, b + a)
    return data.translate(trans_table)

# Stolen from google
def md5Sum(s, salt):
    return hashlib.md5((s + salt).encode()).hexdigest()

flag_aes = "U2FsdGVkX1/A4CVLNIe1W8ClMhbZj4KfPwecI1SDodPne2PXecVMBgxLzZZYBuvQP4Pau5SyrSqlEHjH6ZRvdVqphn8fKVUU9DO8+2iwXLs="

color_combination_salt = "Cfpmebtiwqbtvqihqqmi"
color_combination_hashes = {
    "island2": "88cf335b3e3d3c1b9bb6a0d063f59657",
    "island3": "76998b2425c927aaba89eaeee6bf3814",
    "island4": "9e7c55ae3233a9a17d9106e9b1a91f0f",
    "island5": "ba49f14ef0faf4c3f38c87fb0bcdc607",
    "island6": "d8512e1c7c36ea48e745172fce15fec5",
    "island7": "f292f64f5238bba783297fb176a38ee6",
    "island8": "1f5563ac27bc67f4607b14948fb6e8ed",
}
number_of_combos = {"island2":3,"island3":4,"island4":5,"island5":5,"island6":5,"island7":4,"island8":3}
colors = ["red","green","blue"]

solutions = {}
for island, target in color_combination_hashes.items():
    count = number_of_combos[island]
    found = None
    for seq in itertools.product(colors, repeat=count):
        combo = "".join(seq)
        hash = md5Sum(combo, color_combination_salt)
        if hash == target:
            found = combo
            break
    solutions[island] = found
    
    print(f"{3**count} combinations tried for {island}, found: {found}")
    
# Key is all solution combined
aes_key = "".join(solutions[island] for island in sorted(solutions.keys()))

print(f"AES key: {aes_key}" )

flag_substituted = aes_decrypt(flag_aes, aes_key)
flag_cleartext = substitute_cipher(flag_substituted, "VLCWRYZINFHQEJPBSKUAOGDTXM", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")


print(f"Flag: {flag_cleartext}")