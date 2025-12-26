# PKCS#12

Do you want to get your packet from santa? Due to new security regulations, all recepients must now show a certificate validating their identity.

[🔗 https://pkcs12.julec.tf](https://pkcs12.julec.tf)

[⬇️ handout.zip](./handout.zip)

# Writeup

Seems like the challnge takes a `p12` file with a certificate and private key, validates it against some checks and uses the private key to encrypt the flag which is then returned as base64.

Validations:
 - Issuer CN must be `santaclaus`
 - Subject CN must be `wayne`
 - PFX.macData (Message Authentication Code) must be present

So to create a certificate we can use openssl:

```bash
# 1) CA (issuer CN = santaclaus)
openssl genrsa -out ca.key 2048
openssl req -x509 -new -key ca.key -sha256 -days 3650 -out ca.crt -subj "/CN=santaclaus"
# 2) Leaf (subject CN = wayne)
openssl genrsa -out wayne.key 2048
openssl req -new -key wayne.key -out wayne.csr -subj "/CN=wayne"
openssl x509 -req -in wayne.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out wayne.crt -days 365 -sha256
# 3) Create PKCS#12
openssl pkcs12 -export -nomac -inkey wayne.key -in wayne.crt -certfile ca.crt \
        -out wayne.p12 -passout pass:x -keypbe NONE -certpbe NONE
```

How we got `wayne.p12`. So far so good, but when uploading this to the server we get:

`🔥 The elves squinted at your file and spotted it — no .macData in the PFX sequence. Almost had us!`

Not quite sure on what do do from here but after a bit of discussing with ChatGPT it turns out I need to fake the presence of macData in the PKCS#12 structure. The check is as follows:

```javascript
function PFXMacDataPresent(obj: any) {
  var p12Asn1 = asn1.fromDer(asn1.toDer(obj).getBytes());
  if(!p12Asn1.value || p12Asn1.value.length != 3) {
    return false ;
  }
  return true ;
}
```

It only checks that the top-level PFX SEQUENCE has 3 elements, not that the 3rd element is actually a valid macData structure. ChatGPT also gave me a [patch.py](./assets/patch.py) script to patch the DER file to add a fake 3rd element (an empty string) to the top-level SEQUENCE.

```bash
$ python3 ./assets/patch.py test/wayne.p12 
Wrote test/wayne_patched.p12
```

when using this patched P12 file we get past the check!

![alt text](./assets/image.png)

The base64 string returned can then be decrypted using the private key:

```bash
echo 'Nk3J4QD9LrZGePO4n+1XYjQrewn2/lsMxeWNQNKurene9aB4FYR8AMmT+6NV7gRjlXL9zzVFkZoJdEzSuKVZ15Bn0WL7AMSeLyXbUkaz0qMVhb2uRPNVhNZ0mPIY4RIMBPZJddqz/cOGngbL3FxfiPCf8Km12TPqO2j0gfyd0saYQzKN7kWP4qjLs13YvBDAF9+LTRAp491Xm2nQTZRvUF32j5a4E4PwWCa0kTG3grIOO3am7sJWVuKsu2Vy9tCo6b4c3dRpMVMhXrzY3la1DkaYpGwNGxy3NuNkZvdK5QfqHPP/By7/e3EsAoDRJqXkKGx5kKQ+FS3jAAefqJ4FEQ==' \
| base64 -d \
| openssl pkeyutl -decrypt -inkey wayne.key \
  -pkeyopt rsa_padding_mode:oaep \
  -pkeyopt rsa_oaep_md:sha256 \
  -pkeyopt rsa_mgf1_md:sha256
```

Which gives us the flag!

# Flag

```
JUL{c3rt1f13d_p4c3t_r3c31v3r}
```