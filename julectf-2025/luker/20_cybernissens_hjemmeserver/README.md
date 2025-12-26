# Cybernissens hjemmeserver

Cybernissen har satt opp en hjemmelaget Git-tjener ved hjelp av Gogs, kjørt i en Ubuntu-container. Din oppgave er å kartlegge oppsettet, undersøke konfigurasjonen og finne det skjulte flagget i `/home/git/user.txt`.

Tilgang til SSH med credentials: `Cyber:Cyber123!`

Når du kjører SSH kommandoen under vil Git-tjeneren, Gogs, være tilgjengelig på http://localhost:3000

# Writeup

Quick research on "Gogs RCE" leads to [CVE-2025-8110](https://www.wiz.io/blog/wiz-research-gogs-cve-2025-8110-rce-exploit), which allows arbitrary file overwrite via symlink bypass.

So first create a user, login and create a PAT. 

![Gogs register user](assets/gogs-register-user.png)

Generate a PAT

![PAT](assets/gogs-pat.png)

Then wrote a script to create a repo, create a symlink to `/home/git/.ssh/authorized_keys` and push it to the server using the PAT and password for authentication.

Then used the "putContents" API to write my public key to the authorized_keys file.

I could then SSH into the server as git user without password and read the flag.

![Gogs SSH access](assets/gogs-ssh-access.png)

# Flag

```
JUL{g0gs_on_cybernissens_hjemmeserver}
```