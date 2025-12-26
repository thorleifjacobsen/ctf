# Julespråk-fengsel

Er det et julemirakel? Publikumsfavoritten fra i fjor, julespråk, gjør comeback! Nå som fengsel!

Klarer du å finne passende julespråk?

For de som ikke deltok i fjor, har jeg også lagt med fjorårets oppgave fordi den kan gi viktig informasjon om språket, men denne er altså **IKKE** en del av årets oppgave.

```
ncat --ssl julesprak-fengsel.julec.tf 1337
```

[⬇️ handout.zip](./handout.zip)

# Writeup

Remembering this from last year, even though I cannot find a writeup for it anymore. I started checking the files in the handout. I knew that they have made a binary where emojies means stuff. So I started reversing everything, first with the buildtins by listing them with:

```python
>>> keys = __builtins__.__dict__.keys()
>>> [(e1,e2) for e1 in keys for e2 in keys if ord(e2[0])>128 and e1!=e2 and eval(e1)==eval(e2)]
[('input', '🧣'), ('len', '🥛'), ('print', '🎁'), ('False', '🥶'), ('True', '🏂'), ('bytes', '🦌'), ('range', '🎿'), ('__debug__', '🏂')]
```

Then I did some manual labor to reverse the rest:

| Emoji | Python   |
|:-----:|:--------:|
| 🎀    | `=`      |
| 🎁    | `print`  |
| 🎄    | `for`    |
| 🎅    | `in`     |
| 🎆    | `==`     |
| 🎇    | `)`      |
| 🎈    | `(`      |
| 🎉    | `[`      |
| 🎊    | `]`      |
| 🎵    | `^`      |
| 🎹    | `def`    |
| 🎺    | `,`      |
| 🎿    | `range`  |
| 🏂    | `True`   |
| 🔔    | `if`     |
| 🛷    | `:`      |
| 🤶    | `return` |
| 🥛    | `len`    |
| 🥶    | `False`  |
| 🦌    | `bytes`  |
| 🧝    | `else`   |
| 🧣    | `input`  |
| 🧤    | `!=`     |
| 🧦    | `%`      |
| 📜    | `decode` |
| 🎶    | `strip`  |

Using this I could try to make a script which when evaluated would give me the flag. The handout shows that these are illegal characters:

```bash
abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789,"'()[]=🧣
```

Now back to the task, we need to get the eval statement to generate the text `Julespråk er favorittspråket mitt!` so I started with what I remembered from last year and use numbers. We are allowed to use bitwise operations and we have `True` as an emoji.

```python
>>> True << True
2
>>> True << True << True
4
>>> True << True << True << True
8
```

As you see we can make powers of two. So I made a script where it builds a string using `bytes([...]).decode()` and finally got the flag.

See [solve.py](./solve.py) for the full solution script.

# Flag

```
JUL{Jul3språk_j3g_h4r_s4vn3t_d3g_5ånn!}
```