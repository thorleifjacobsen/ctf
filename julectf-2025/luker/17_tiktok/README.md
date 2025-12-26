# TikTok

Cyber har prøvd ut et nytt sosialt medium for å poste videoer. Alt ser tilsynelatende normalt ut, men det gjemmer seg en kode over de tre siste videoene. Klarer du å finne koden? Bruk flaggformatet `JUL{kode}`. Flagget er case-insensitivt.

# Writeup

By looking at the three videos [v1.mp4](./assets/v1.mp4), [v2.mp4](./assets/v2.mp4) and [v3.mp4](./assets/v3.mp4) we can see some hidden messages.

## Video 1:

![alt text](./assets/hemmelig.png)

```bash
base64decode(Y3liZXI) = cyber
```

Som blir `JUL{cyber`

## Video 2:
![socks](./assets/socks.png)

Binært:
```bash
01011111 = _
01100010 = b
01101100 = l
``` 
![morse](./assets/melk.png)

Morse:
```bash
   ..  = i
  .-.  = r
..--.- = _
```

som blir `JUL{cyber_blir_`

## Video 3:

Videoen viser at han scroller på Kode24 med et kryssord som ser litt jalla ut. 

![alt text](./assets/crossword.png)
som blir `JUL{cyber_blir_influenser}`

# Flag

```
flag{cyber_blir_influenser}
```