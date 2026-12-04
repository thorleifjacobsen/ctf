# superstition

find flag, it lies somewhere on the server.

http://challenges.ctf.sikt.no:5001/?page=home.php

# Writeup

Quickly seeing the `home.php` in the URL we guessed it had to be LFI. Testing a lot we finally understood that they had a string replace on `../` so we had to use `..././` to bypass it. When that was up we got `/etc/passwd` which showed me the user `flaguser`. 

![etc/passwd](image.png)

I then tried to get the flag with `/home/flaguser/flag.txt` and got the flag.

![flag](image-1.png)

Url for solution was:

```
http://challenges.ctf.sikt.no:5001/?page=..././..././..././home/flaguser/flag.txt
```