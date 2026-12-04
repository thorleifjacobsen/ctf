# Strange Calc

Author: @JohnHammond

Attachments:

[⬇️ calc.zip](./calc.zip)

# Writeup

The `calc.exe` is packed, after unpacking it I could see it was a compiled AutoIt script. Decompiling it gives [script.au3](./script.au3).

The script checks for admin, then base64 decodes the big `$a` string (`CryptStringToBinaryA` with flag `1` is base64), writes it to a hidden random `.jse` file and runs it with `wscript.exe`.

Base64 decoding `$a` gives something starting with `#@~^`, which is an encoded JScript (`JScript.Encode`). After decoding that I got the script in [vbencoded.js](./vbencoded.js) (I added some `console.log` to it). It contains a uuencoded string:

```javascript
var m = "begin 644 -\nG9FQA9WLY.3(R9F(R,6%A9C$W-3=E,V9D8C(X9#<X.3!A-60Y,WT*\n`\nend";
```

which is decoded and used as the password for a new admin user:

```javascript
var o = [
    "net user LocalAdministrator " + n + " /add",
    "net localgroup administrators LocalAdministrator /add",
    "calc.exe"
];
```

Running the decoder with node (or just uudecode in python, `binascii.a2b_uu`) gives the flag.

# Flag

```
flag{9922fb21aaf1757e3fdb28d7890a5d93}
```
