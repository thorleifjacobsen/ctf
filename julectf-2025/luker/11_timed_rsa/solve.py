from pwn import *

r = remote("timed-rsa.julec.tf", 1337, ssl=True, sni="timed-rsa.julec.tf")
r.recvuntil(b"n= ")
n = int(r.recvline().strip())
r.recvuntil(b"e= ")
e = int(r.recvline().strip())
r.recvuntil(b"ct= ")
ct = int(r.recvline().strip())
r.recvuntil(b"[DEBUG] verifying one of my primes\n")
debug_info = r.recvuntil(b"\n").decode().strip()
bitstring = debug_info.replace("h", "1").replace("l", "0")

p = int(bitstring, 2) # Prime 1
q = n // p # Calculate prime 2
d = pow(e, -1, (p - 1) * (q - 1)) # Compute private key d
pt = pow(ct, d, n) # Decrypt the ciphertext
pt_bytes = pt.to_bytes((pt.bit_length() + 7) // 8, 'big') # Convert plaintext integer to bytes
print(f"pt = {pt_bytes.decode()}") # Print the flag

r.close()