# Julegavehavari

***Av Jonas Jore***

Det nærmer seg langt på natt når telefonen din ringer. Det er alvene nede på Julegavefabrikken som forteller at Julegavemaskinen er ikke-responsiv - og de vet ikke hvordan de kan fikse den!

Dette skjer fra tid til annen, men du er en dyktig feilsøker og vet at den beste måten å løse etthvert tekniske problem på, er ved å skru av og på igjen. Du vet også at maskinen kun kan overstyres (for å f. eks. gjennomføre restart) ved å skrive inn en sikkerhetsnøkkel. Og siden Nissen var på sikkerhetsseminar tidligere i år, rulleres denne nå hver 24. time basert på utførte operasjoner i Julegavemaskinen dagen før. Du ber derfor om å få loggen fra alvene.

Julegavemaskinen er gammel og kiler seg enkelt fast dersom båndet får lov å stå stille for lenge. Derfor har alvene lagt inn ekstra PROCESS kommandoer for å sikre at maskinen går kontinuerlig.

## Fremgangsmåte
I loggen finnes 3 typer kommandoer:

* ADD <pakke>- Ordre om ny gave som skal produseres
* PROCESS - Den gaveordren som har ventet lengst blir produsert. Den første bokstaven i gaven er en del av nøkkelen. Hvis ingen gaver er i kø, legges det til en X
* COUNT - Julegavemaskinen viser hvor mange gaver som venter på å bli produsert. Det sist sifferet i dette tallet er del av nøkkelen.

Resultatet, bestående av både tall og bokstaver, er nøkkelen du trenger for å få Julegavemaskinen restartet

📎 [input.txt](./input.txt)

# Solution

```python
input = open('input.txt', 'r').read().strip().split("\n")
tasks = []
for line in input:
    line = line.split()
    command = line[0]
    param = line[1] if len(line) > 1 else None
    
    if command == "ADD":
        tasks.append(param)
    elif command == "PROCESS":
        # Pop the oldest task
        task = tasks.pop(0)
        print(task[0], end='')
        
    elif command == "COUNT":
        print(str(len(tasks))[-1], end='')
print()
```

# Flag

````
KRKSBS9G9112S1B11B00KS4T6B6SG6FBM4790BBBTM7B7RBG69B2FFSPSLBMMRBK890RT1FBF8TBS37KKR00BBLP8K7BKR4S6F77B7SK2B1KBBBGT2BKKSD2
```