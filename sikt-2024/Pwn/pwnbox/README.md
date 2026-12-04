# pwnbox

Pwn the server to get the flag, the server-ports hide between 7000 and 8000

challenges.ctf.sikt.no

# Writeup

Used nmap to scan the ports between 7000 and 8000

```bash
$ nmap -p 7000-8000 challenges.ctf.sikt.no
Starting Nmap 7.80 ( https://nmap.org ) at 2024-10-07 08:34 UTC
Nmap scan report for challenges.ctf.sikt.no (13.48.166.53)
Host is up (0.0015s latency).
rDNS record for 13.48.166.53: ec2-13-48-166-53.eu-north-1.compute.amazonaws.com
Not shown: 999 closed ports
PORT     STATE SERVICE
7203/tcp open  unknown
7204/tcp open  unknown

Nmap done: 1 IP address (1 host up) scanned in 0.13 seconds
```

7204 is SSH and 7203 is the HTTP

The HTTP server has a file uploader which allows me to upload files.

http://challenges.ctf.sikt.no:7203/uploads/Quack.png

We uploaded a reverse shell in PHP but we saw later on that the server is Python. So we tried getting `id_rsa` but then we got a file listing. 

`Files on server: readme.txt, test.png.php, test.php, Quack.png`

Then opening `readme.txt` shows:

```
Welcome to the webserver git repository!

Remember to delete this file before starting the server! Dont leak the server password!
Username: dustin   Password: dustin55534llol
```

Not finding much when logging into this user, we can upload files wherever we want on the system using the file uploader as root, can we exploit that?

![alt text](image.png)

Seems like the goal is the `admin` user. After a bit of testing, uploading files everywhere. Someone on my team suggested to upload keys to authorized_keys in root. And there we go.

![alt text](image-1.png)

Success, and we could just do `ssh root@localhost` to gain root. Flag was found in `/home/admin/flag.txt`

```
SiktCTF{Do_You_Know_How_To_Pwn?}
```

Finally with `root` we could remove all traces of my upload frenzy. Not sure if we stole someone's keys there.