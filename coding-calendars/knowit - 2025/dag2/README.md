# Nissemor's oppskriftshjul 

***Av Jonas Jore***

Favorittretten til Julenissen er julegrøt, noe Nissemor vet veldig godt. Så når hun koker grøt, sløser hun ikke med tiden. Hun har derfor effektivisert hele prosessen, helt ned vil hvordan oppskriftene blir presentert (selv om hun selvsagt kan dette på rams, liker hun å se oppskriftene).

Løsningen er at hver oppskrift er lagret på et slags hjul eller dreieskive. Nissemor ser kun en linje av gangen. Når hun er ferdig med en linje, roterer skiva et hakk og presenterer neste linje. Hun er også veldig stolt over sikkerheten; hun har nemlig kryptert hver linje slik at de kun kan leses i hjulet. Dvs, hun har flyttet alle bokstaver et hakk fram for hver linje, også blir de gradvis flyttet et og et hakk i alfabetet til den linjen skal vises - og da er ordet "dekryptert". Ingen har hatt hjerte til å fortelle henne at det finnes bedre måter å kryptere på.

Det som nå har skjedd, er at "dekrypteringen" har sluttet å virke. Bokstavene blir derfor ikke flyttet som de skal etterhvert som nye linjer blir vist. Kan du dekryptere linjene for henne?

📎 [input.txt](./input.txt)

# Solution

Used cyberchef and rotated the letters by -1 for each line

![cyberchef](./cyber.png) 

I got `Da Var Grøten Riktig Igjen` I did manually rotate the `ø` to `y`. But nothing worked, tried leaving the `ø`as is, nothing still. Annoyed I let this task go until a friend mentioned that it did not have any spaces. So I removed the spaces and got solve!

Now to the Coding part..

```python
input = open('input.txt', 'r').read().strip().split()
alphabet = "abcdefghijklmnopqrstuvwxyzæøå"
alphabet += alphabet.upper()
for idx, line in enumerate(input):
    idx = (idx * -1) - 1
    for char in line:
        print(alphabet[(alphabet.index(char) + idx) % len(alphabet)], end='')
print()
```

# Flag

```
DaVarGrytenRiktigIgjen
```