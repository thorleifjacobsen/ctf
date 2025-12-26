# Snille og slemme barn

***Av Audun Berget***

Julenissen trenger hjelp! Det er bare noen få dager igjen til julaften, og på Nordpolen er det full panikk! Julenissen har nemlig mistet oversikten over hvem som har vært snille, hvem som har vært slemme – og hvem som har vært ekstra snille med å bake pepperkaker i årets snill og slem liste

For å rekke juleleveringene trenger nissen en magisk sorteringshjelper, men han trenger bare å vite om de 3 snilleste og 3 slemmeste barna. Hver gode handling teller dobbelt så mye som hver slemme handling, og hver pepperkake gir en ektra bonus.

I listen under har hvert barn fått karakterer basert på deres oppførsel i året som har gått. I fjor var listen betydelig kortere:

```
navn,snill,slem,pepperkaker
Aksel,81,14,0
Nora,4,3,11
Magnus,96,65,18
Thea,91,12,13
Eira,87,24,7
Linus,55,36,13
Frida,69,53,14
Hugo,46,58,9
Julie,78,43,13
Sindre,1,37,0
```

Som ga følgende resultater:

```
Thea 4445,Eira 3855,Magnus 3445,Hugo 985,Nora 290,Sindre -875
```

Får du til å hjelpe nissen med årets liste?

📎 [input.txt](./input.txt)

# Solution

First we had to solve for the scoring system. We're dealing with x as good, y as bad and z as cookies. We know that `1x = 2y`. Using Sindre and Nora's equations we can solve for x, y and z pretty quickly, thanks to some help from my better half who is way better at math than me:

### Sindre

$$x - 37y + 0z = -875$$
$$2y - 37y = -875$$
$$35y = -875$$
$$\frac{35y}{35} = \frac{-875}{35}$$

So now we know that 
$$y = 25$$
$$x = 2y = 50$$

## Nora

$$4x - 3y + 11z = 290$$

$$200 - 75 + 11z = 290$$

$$11z = 290 - 200 + 75$$

$$\frac{11z}{11} = \frac{165}{11}$$

$$z = 15$$

Now we have the scoring system:
- Good: 50 points
- Bad: -25 points
- Cookies: 15 points


### The code

```python
import csv

scoreName = {}

with open('input.txt', newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    data = list(reader)

for row in data:
    snill = int(row['snill'])
    slem = int(row['slem'])
    pepperkaker = int(row['pepperkaker'])
    score = snill * 50 - slem * 25 + pepperkaker * 15
    row['score'] = score
    
    scoreName[score] = row['navn']
    
sorted_scores = sorted(scoreName.keys(), reverse=True)
    
for score in sorted_scores:
    name = scoreName[score]
    print(f"{name}: {score}")
        
top3_good = sorted_scores[:3]
top3_bad = sorted_scores[-3:]

print(top3_bad)
print(top3_good)

# Print all
for good in top3_good:
    print(f"{scoreName[good]} {good},", end='')
for bad in top3_bad:
    print(f"{scoreName[bad]} {bad},", end='')
print()
```

# Flag

```
Helene 5080,Live 4760,Håkon 4610,Rikke -1900,Tiriline -2050,Sofie-Lykke -2150
```