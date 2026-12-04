# TXT Message

Author: @JohnHammond

Hmmm, have you seen some of the strange DNS records for the `ctf.games` domain? One of them sure is [od](https://en.wikipedia.org/wiki/Od_(Unix))d...

# Writeup

Found quickly the TXT records showing a number of values. `OD` is a link which shows a Wiki page for the Unix command `od`. The values are octal numbers. Decoding the octal numbers on [CyberChef](https://gchq.github.io/CyberChef/#recipe=From_Octal('Space')&input=MTQ2IDE1NCAxNDEgMTQ3IDE3MyAwNjEgMDY0IDE0NSAwNjAgMDY3IDA2MiAxNDYgMDY3IDA2MCAwNjUgMTQ0IDA2NCAwNjUgMDcwIDA3MCAwNjIgMDY0IDA2MCAwNjEgMTQ0IDA2MSAwNjQgMDYxIDE0MyAwNjUgMDY2IDA2MiAxNDYgMTQ0IDE0MyAwNjAgMTQyIDE3NQ&oeol=VT)) gives the flag.

![txt records](image.png)

# Flag

```
flag{14e072f705d45882401d141c562fdc0b}
```
