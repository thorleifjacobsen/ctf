sodaMachines = open("julebrusmaskiner.txt").read().strip().split("\n")
productions = {}

for machine in sodaMachines:
    parts = machine.split(", ")
    name = parts[0].strip()
    temperature = int(parts[1].split(" ")[1][:-1])
    water = int(parts[2].split(" ")[1][:-1])
    carbonation = int(parts[3].split(" ")[1][:-1])
    
    if not 95 <= temperature <= 105:
        continue  # Skip invalid temperatures
    
    if not 400 <= water <= 1500:
        continue  # Skip invalid water levels
    
    if not 300 <= carbonation <= 500:
        continue  # Skip invalid carbonation levels
    
    # print(f"Processing {name} with temp {temperature}, water {water}, carbonation {carbonation}")
    
    waterDiff = water - 100
    carbonationDiff = carbonation // 10
    total = waterDiff + carbonationDiff
    
    if temperature >= 100:
        adjustment = total // 40
        total -= adjustment
    
    if name not in productions:
        productions[name] = 0
        
    productions[name] += total
    

bestMachine = max(productions, key=productions.get)
totalProduction = sum(productions.values())
print(f"{totalProduction} {bestMachine.lstrip("Maskin ")}")