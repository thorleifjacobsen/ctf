# Cookie clicker

Klarer du å samle inn 1 000 000 000 julecookies for å få den hemmelige gaven Cyberlandslagsnissen har gjemt? Applikasjonen er visstnok laget med et "blazingly" raskt rammeverk, men ting kan alltid gå litt galt nå som nissen er borte...

[🔗 https://cookie-clicker.julec.tf](https://cookie-clicker.julec.tf)

# Writeup

Tried to find out what framework this was built with, after googling a bit I found "Blazor" which is a web framework from Microsoft using WebAssembly (WASM). Then I found this [site](https://exploit-notes.hdks.org/exploit/web/framework/blazor/) explaining blazor exploits. 

That showed me a link to [/_framework/blazor.boot.json](./blazor.boot.json) which listed all the wasm files used. Downloaded [chall.wasm](./chall.wasm) and loaded them into ILSpy which supposedly can open wasm files.

Found this function which seems to build up the cookie clicker app. It also shows that it runs a `decryptFlag` function with the clicked amount when we reach the goal.

![alt text](./assets/buildup.png)

The decrypt flag function looks like this:

![alt text](./assets/decrypt_flag.png)

```c
using System;
using System.Linq;
using System.Text;

private string DecryptFlag(double key)
{
	byte[] array = Convert.FromBase64String(new string(("=kc86vOFEczPvg1R3ZGbcaYtlqq2cev5vzRDhJCBfl0dlVpyJWL" + "pRvdn4L+EU9QPmMAQP9HZUO4i8m62CDf+pbxB1ojKMckd+tDmCe" + "L9vm9x4Du4awAN21iXJZ3ZWyp31aa0d/M+lLxHI0DJTdUTuUGkF" + "qdusWdwPnf6FJAZ/kyVFVnKpRJhzu7rYTs8jneHHQWIigVT3FDb").Reverse().ToArray()));
	byte[] array2 = new byte[array.Length];
	for (int i = 0; i < array.Length; i++)
	{
		byte b = (byte)((0x5A ^ ((i * 13) & 0xFF)) & 0xFF);
		array2[i] = (byte)(array[i] ^ b);
	}
	string hex = Encoding.ASCII.GetString(array2);
	byte[] source = (from num in Enumerable.Range(0, hex.Length / 2)
		select Convert.ToByte(hex.Substring(num * 2, 2), 16)).ToArray();
	int xorKey = (int)(key % 123.0);
	return new string(source.Select((byte b2) => (char)(b2 ^ xorKey)).ToArray());
}
```

Using this we can make a python script doing the exact same operations to get the flag:

```python
import base64

KEY = 1_000_000_000
xor_key = KEY % 123

s = (
    "=kc86vOFEczPvg1R3ZGbcaYtlqq2cev5vzRDhJCBfl0dlVpyJWL"
    "pRvdn4L+EU9QPmMAQP9HZUO4i8m62CDf+pbxB1ojKMckd+tDmCe"
    "L9vm9x4Du4awAN21iXJZ3ZWyp31aa0d/M+lLxHI0DJTdUTuUGkF"
    "qdusWdwPnf6FJAZ/kyVFVnKpRJhzu7rYTs8jneHHQWIigVT3FDb"
)

# reverse string, base64-decode
data = base64.b64decode(s[::-1])

# stage1: XOR each byte with (0x5A ^ (i*13))
stage1_bytes = bytearray()
for i, b in enumerate(data):
    mask = 0x5A ^ ((i * 13) & 0xFF)
    stage1_bytes.append(b ^ (mask & 0xFF))

# Convert to hex strings
hex_str = stage1_bytes.decode("utf-8")

# convert hex string -> bytes
raw = bytearray.fromhex(hex_str)

# Finally xor with xor_key
out = bytearray()
for b in raw:
    out.append(b ^ xor_key)

flag = out.decode("utf-8")
print(flag)
```


# Flag

```
JUL{w3bc1l_1s_just_4_wr4pp3r_f0r_dlls_4nd_d3c0mp1l1ng_th3m_1s_n0t_d1ff1cult}```