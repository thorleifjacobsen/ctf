
from pwn import *

s = "Julespråk er favorittspråket mitt!".encode("utf-8")
charMap = {}
charMap[74] = "1<<1|1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1"
charMap[117] = "1|1<<1<<1|1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1" 
charMap[108] = "1<<1<<1|1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1" 
charMap[101] = "1|1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1" 
charMap[115] = "1|1<<1|1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1" 
charMap[112] = "1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1" 
charMap[114] = "1<<1|1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1" 
charMap[195] = "1|1<<1|1<<1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1<<1"
charMap[165] = "1|1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1<<1"
charMap[107] = "1|1<<1|1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1"
charMap[32] = "1<<1<<1<<1<<1<<1"
charMap[102] = "1<<1|1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1"
charMap[97] = "1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1"
charMap[118] = "1<<1|1<<1<<1|1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1"
charMap[111] = "1|1<<1|1<<1<<1|1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1"
charMap[105] = "1|1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1"        
charMap[116] = "1<<1<<1|1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1"  
charMap[109] = "1|1<<1<<1|1<<1<<1<<1|1<<1<<1<<1<<1<<1|1<<1<<1<<1<<1<<1<<1" 
charMap[33] = "1|1<<1<<1<<1<<1<<1"

replacements = {
    "=": "🎀",
    ")": "🎇",
    "(": "🎈",
    ",": "🎺",
    "bytes": "🦌",
    "1": "🏂",
    "0": "🥶",
    "[": "🎉",
    "]": "🎊",
    "decode": "📜",
}

emoji_string = "bytes(["
for c in s:
    math = charMap[c]
    emoji_string += str(math) + ","  # komma mellom
    
emoji_string = emoji_string[:-1]  # fjern siste komma
emoji_string += "]).decode()"

print(f"Payload before replacements:\n{emoji_string}\n")

for k, v in replacements.items():
    emoji_string = emoji_string.replace(k, v)

print(f"Payload after replacements:\n{emoji_string}\n")

elf = ELF("./app/julespråk", checksec=False)
context.binary = elf
context.log_level = "warn"
# p = process([elf.path.encode(),"app/server.js".encode()])
p = remote("julesprak-fengsel.julec.tf", 1337, ssl=True, sni="julesprak-fengsel.julec.tf")
p.recvuntil(b"e: ")
p.sendline(emoji_string.encode("utf-8"))
print(p.recvall().decode())
p.close()