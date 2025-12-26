# Julevev

Etter suksessen med julespråk prøvde jeg meg på julevev i år. Men noen ser ut til å ha stjålet flagget mitt. Kan du hjelpe meg å få det tilbake?

[⬇️ innbrudd.pcap](./innbrudd.pcap)

# Writeup

Upon opening the pcap we see a few http requests.

![alt text](./assets/wireshark_http.png)

One of them requests a flag and looking at this give us a few bytes.

![alt text](./assets/bytes.png)

`c1d1f19cdaffe697f0dc58baeae2c382d4e5d384bcede89cdad5f385f3de96baeae2c382d4d2f02bd3d5fbeab5edece93384bcc6c79cdad5d685f3faa41585f3e2e9bbeacbebd3d5fbeab5eddbca9ceb84d385f3efc7bbeacbedd3d5f9de640f`

Now decoding this shows jibberish so there must be more, we dumped [all files](./filedump/) and found a website 

![alt text](./assets/website.png)

Source shows emojies where text are and opposite.

![alt text](./assets/source.png)

This is done by using a font file which replaces emojies with plaintext. There is a comment in the HTML with emojies, uncommenting and showing the page in a browser gives us another secret in plaintext.

`/cmd? -> Husk å fjern i produksjon. XOR-nøkkel er '#JulErKult'`

Using this key to xor the bytes we got earlier gives us a few emojies in [CyberChef](https://gchq.github.io/CyberChef/#recipe=From_Hex('Auto')XOR(%7B'option':'UTF8','string':'%23JulErKult'%7D,'Standard',false)&input=YzFkMWYxOWNkYWZmZTY5N2YwZGM1OGJhZWFlMmMzODJkNGU1ZDM4NGJjZWRlODljZGFkNWYzODVmM2RlOTZiYWVhZTJjMzgyZDRkMmYwMmJkM2Q1ZmJlYWI1ZWRlY2U5MzM4NGJjYzZjNzljZGFkNWQ2ODVmM2ZhYTQxNTg1ZjNlMmU5YmJlYWNiZWJkM2Q1ZmJlYWI1ZWRkYmNhOWNlYjg0ZDM4NWYzZWZjN2JiZWFjYmVkZDNkNWY5ZGU2NDBm&oeol=NEL)

`⛄🍭✨{🎆🐿🧝🧸🪵🎆🧜_🎆🧜_🌲🧝🎇_🧛🧟🎆🐿🧙🪵🧙🌲!}`

Pasting this into the HTML and reloading shows us the flag in cleartext.

![alt text](./assets/flag.png)

# Flag

```
JUL{emojier_er_god_stemning!}
```