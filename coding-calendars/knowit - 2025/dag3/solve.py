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