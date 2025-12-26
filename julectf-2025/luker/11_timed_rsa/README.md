# timed_rsa

We received RSA public keys with an encrypted message, but it seems we are receiving something more?

```
ncat --ssl timed-rsa.julec.tf 1337
```

# Writeup

Server sends this information:

```bash
$ ncat --ssl timed-rsa.julec.tf 1337
welcome to uber secure RSA services.
i managed to complete my code just in time!

generating keys... 
n= 121493958577092876680595380550820185577608074277457322357176343488923565088771249018127303335000121548657313711378551625810602990807281675474049082239628558803225180100035669883736874028032490298177295227643500098871225682187808044441452532823142428200680928355418242812923647804886764806600116285172468709451
e= 65537
encrypting FLAG ...
ct= 96311154965439280872136044418525282538654203407261594716788051847570834585584268443323076169222400696554231589828510796278112771317071593068197841619563276749074833042913262008301355530829808524233697356609483534409976248201319860286025160065723303663444829956937996675498224615715051715673221665182160139294
almost done!
DEBUG mode active..
[DEBUG] verifying one of my primes
hhlhhhhhhlhhlllhlhllhlllhllllllhlhllhlhlllllhhhlhllllhllhhhhhhllhlhlhllhhlhlhhhlhllhhhhllllhhhlhllhhhhhllhllhhhhlllllhlhllhhhhhhhhlhllhlllhlllhlhhllllhlhhhllllllhhhhlllhhlhhhhlllhhhlhllllllhhhhlllhllhhhhhhhlhllhllhlhlhhhhhlhlhlhlllhlhhlhhlhhllhhlllllhllhhhlhhlhlllhlhlhlllhhhllhhhhlllllhllhlllhhhhlhhhlhhlhlhllhllhlllhhhhlhllllhlhhllhlhhhllllhlllllllhlhhllhllhlhhhlhhlhlhhhhhhhhhlhlhllhhllhlhhhlhllhllhhlhlhlhlllhhllllhhlllllhhlllhlllhlllllhlllhllhlhlhhllhlhlhlhhllhhhhllhlhllhlhllhlhhllhhlhhlhhhhhhlhllhlhhh
[DEBUG] done
```  

A RSA encryption challenge, we get n, e and ct. The twist here is that it seem to send one of the primes as binary data with `h` and `l` representing high (1) and low (0).

First I need a lookup table for the variable names to remember what all are.

| Var   | Meaning                  |
|:-----:|:-------------------------|
| n     | Modulus (p × q)          |
| e     | Public exponent          |
| d     | Private exponent         |
| p     | Prime 1                  |
| q     | Prime 2                  |
| ct    | Ciphertext               |
| m     | Message as integer       |
| (n,e) | Public key               |

On a standard RSA encryption we have:

```python
from Crypto.Util.number import getPrime

message = "Hello, World!"
m = int.from_bytes(message.encode(), 'big')

p = getPrime(1024)  # Sent as binary data
q = getPrime(1024)
e = 65537
n = p * q
ct = pow(m, e, n)
```

This generates these values:

```python
ct = 7947561595252794682...
n = 1444851268104416...
e = 65537
```

Usages of this in the wild usually only gives `n`, `e` (publickey) and `ct`. Using the publickey you can verify signatures and encrypt messages, but cannot decrypt messages since you need the private key `d` for that. The private key is generated using the two primes `p` and `q`. 

A very simplified two-way RSA version of the communication between two users could be (Client 1: John, Client 2: Jane):

1. John sends his public key (n, e) to Jane
2. Jane generates a secret key (d) and encrypts it using John's public key
3. Jane sends the encrypted secret key (ct) to John
4. John decrypts the secret key using his own private key (p, q → d)
5. John and Jane can now communicate using that shared secret key

To reverse an encryption we need to calculate `d` first.

```python
d = pow(e, -1, (p-1)*(q-1))
m = pow(ct, d, n)

m_bytes = m.to_bytes((m.bit_length() + 7) // 8, 'big')

message = m_bytes.decode()
print(message) # Hello, World!
```

So using the 3 values we got from the server (`ct`, `n`, `e`) we cannot decrypt the message since we need the private key `d`. But! since we also get one of the primes (`p`), we can easily compute the other prime (`q`) using:

```python
q = n // p
```

Knowing both primes (`p` and `q`), we can compute the private exponent `d` using the formula:

```python
d = pow(e, -1, (p-1)*(q-1))
```

Putting it all together we get the following code to retrieve the flag:

```python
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
```

# Flag

```
JUL{71m3_15_0f_3553nc3}
```