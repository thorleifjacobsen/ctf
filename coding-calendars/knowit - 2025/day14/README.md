Routing Panic

***Av Gaute Rauboti***

Det er mange pakker som skal leveres til mange barn over hele kloden. Julenissen bruker derfor teknologi for å hjelpe med det. Og nå har han nettopp fått oppdatert sitt Gift Routing Network (GRN), som holder kontroll på rutene sleden følger, gavefabrikk-data og real-time oppdatering i Nice&Naughty-systemet - hvor de har full oversikt over hvilke barn som er snille og ikke.

Men, oppdateringen har ikke gått smertefritt. De har nemlig fått introdusert recursive routes som gjør at pakker spinner i loop. Du har blitt gitt '[denne oversikten](./input.txt)' over ruter og tid. Hver linje ser ca slik ut `R12 -> R34 (4)`, som forteller deg at det er en kobling fra R12 til R34, som bruker 4 millisekunder.

Din oppgave er å finne den loopen som tar kortest tid (målt i millisekunder) fra en node og tilbake igjen til seg selv. Svaret angis på format som viser hvilken node loopen starter og slutter på, hvilke den er innom, pluss den totale tiden det tar f.eks. `R1 -> R56 -> R12 -> R1 (9)`. Svaret må begynne på den lavest nummererte noden.

# Solution

```python
input =  open('input.txt').read().strip().split('\n')
routes = {x[0]: (x[2], int(x[3].strip('()'))) for x in [line.split() for line in input]}

def find_cycle_time(current_node, start_node, visited, total_time):
    
    # Stop recursion if we revisit a node
    if current_node in visited:
        return False, None
    
    # Add this node to visited
    visited.add(current_node)
    
    next_node, time = routes[current_node]
    total_time += time
    
    # If we reached the start node, return total time
    if next_node == start_node:
        return total_time, visited
    
    # If not , continue to the next node
    return find_cycle_time(next_node, start_node, visited, total_time)

shortes_cycle = 999999
shortes_cycle_route = None
for route in routes:
    cycle_time, route = find_cycle_time(route, route, set(), 0)
    
    # Most likely a forever route
    if not cycle_time:
        continue
    
    if cycle_time < shortes_cycle:
        shortes_cycle = cycle_time
        shortes_cycle_route = route
       
# Sort route to start from lowest numbered node remember R in start
shortes_cycle_route = sorted(shortes_cycle_route, key=lambda x: int(x[1:]))
shortes_cycle_route = ' -> '.join(shortes_cycle_route)
print(f"{shortes_cycle_route} ({shortes_cycle})")
```

# Flag

```
R62 -> R63 -> R64 (11)
```