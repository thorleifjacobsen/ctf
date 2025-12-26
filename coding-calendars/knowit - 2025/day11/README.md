# Pakklistekrise

**_Av Ingrid Liabakk Eriksen_**

Julen nærmer seg! Nissen gjør de siste forberedelsene før morgendagens tur med sleden. Han har nå kommet til pakkingen av gavesekken, men oppdager til sin store forskrekkelse at ingen har dobbeltsjekket pakklisten! Julesleden er nemlig en nyere modell. Den er mye mer komfortabel for en Julenisse i sin beste alder på lange turer, men den tåler ikke like høy vekt som den forrige. Så pakklisten er nå altfor lang, og nissen må velge hvilke gaver som skal være med. Det trenger han din hjelp til!

Han gir deg derfor [pakklisten](./input.txt). Øverst har han skrevet hvor stor vekt den nye sleden kan ta. Deretter følger gavene, hver med tre verdier slik: gave,vekt,glede Gave er navnet på pakken, vekt er hvor tung pakken er og glede er hvor mye glede den gir til barnet som mottar den.

Nissen ønsker selvfølgelig å ta med så mange gaver som mulig, slik at flest mulig barn blir mest mulig glad innenfor den tilgjengelige kapasiteten på sleden.

## Eksempel

Gitt følgende pakkliste kan du oppnå en glede på 90,3

```
20
dukke,5,30
lego,10,50
sokker,8,40
klementin,4,10
```

# Solution

```python
from itertools import combinations

lines = open("input.txt").read().strip().split("\n")
capacity = int(lines[0])
gifts = [(name, int(w), int(j)) for line in lines[1:] for name, w, j in [line.split(",")]]
names = [g[0] for g in gifts]

best_joy = 0
best_sacks = []

total_combos = 0

for r in range(1, len(names) + 1):
    for c in combinations(names, r):
        # Just to keep track
        total_combos += 1

        # Sum weight and joy for this combination
        total_weight = sum(weight for name, weight, _ in gifts if name in c)
        total_joy = sum(joy for name, _, joy in gifts if name in c)

        # Check if within capacity and if best joy
        if total_weight <= capacity:
            if total_joy > best_joy:
                best_joy = total_joy
                best_sacks = [(c, total_weight, total_joy)]
            elif total_joy == best_joy:
                best_sacks.append((c, total_weight, total_joy))

        if total_combos % 100000 == 0:
            print(f"Checked {total_combos} combinations...")

print("Best joy:", best_joy)
for c, w, j in best_sacks:
    print("Count:", len(c))
    print("Weight:", w)
    print("Joy:", j)
    print("Gifts:", c)
```

# Flag

```
570,9
```
