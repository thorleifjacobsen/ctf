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