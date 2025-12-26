# Nissens treningsøkt

***Av Gaute Rauboti***

I jula blir det mye julekaker på nissen. Derfor er det også viktig med god mosjon. Julenissen har derfor en egen løype han jogger nå og da for å holde kaloriene i sjakk. Terrenget er variert for at nissen ikke skal kjede seg mens han jogger.

S: Lett snødekke hvor nissen bruker vanlig mengde energi på å jogge B: Busker hvor nissen bruker dobbelt så mye energi D: Dypere snø hvor nissen bruker tre ganger så mye energi på å jogge igjennom I: Is hvor nissen bare sklir over, og ikke bruker noe energi P: Pepperkakestasjon. Nissen får en pepperkakemann og bruker ingen energi. Hvis nissen har brukt energi på de 2 foregående, får han den energien tilbake.

Nissen er overraskende sprek for en mann i sin alder, og starter treningsøkten med 3000 energi. Hver bokstav representerer 10 meter av løypa og han bruker vanligvis 5 energipoeng for hver 10. meter. Hvor langt klarer nissen jogge før han er tom for energi og Rudolf må slepe han tilbake? NB: Nissen er en stolt herremann, og teller bare hver fullførte 10. meter.

📎 [track.txt](./track.txt)

# Solution

```python
track = open('track.txt', 'r').read().strip()
energy = 3000
usage = 5

energyLevels = []
steps = []

def getEnergyUsage(letter):
    if letter == 'S': # Lett snødekke, vanlig mengde energi
        return usage
    elif letter == 'B': # Busker, dobbel mengde energi
        return usage * 2
    elif letter == 'D': # Dype spor, tredobbelt mengde energi
        return usage * 3
    else: # Ukjent tegn
        return 0

for idx, c in enumerate(track):

    energy -= getEnergyUsage(c)

    if c == "P": # Pepperkake stasjon
        energy += getEnergyUsage(track[idx-1]) # Energien før de to siste
        energy += getEnergyUsage(track[idx-2]) # Energien før de to siste

    if energy < 0:
        break

    # Print how many steps in track we have passed + how much energy left
    print(c,"->", end=' ')
    print("{}m: ".format(len(energyLevels) * 10), end='')
    print("{} energy".format(energy))
```

# Flag

```
12980
```